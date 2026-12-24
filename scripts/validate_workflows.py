#!/usr/bin/env python3
"""Static security checks for GitHub Actions workflows."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
WORKFLOW_DIR = ROOT / ".github" / "workflows"
ERRORS = []
ACTION_RE = re.compile(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+@[0-9a-f]{40}")

workflow_files = sorted(
    path for path in WORKFLOW_DIR.iterdir()
    if path.is_file() and path.suffix in {".yml", ".yaml"}
)
if not workflow_files:
    ERRORS.append("No GitHub Actions workflow files were found.")

for path in workflow_files:
    lines = path.read_text(encoding="utf-8").splitlines()
    step_starts = [
        index for index, line in enumerate(lines)
        if re.match(r"^\s+-\s+name:\s*", line)
    ]
    for index, line in enumerate(lines):
        match = re.match(r"^\s*uses:\s*([^\s#]+)", line)
        if not match:
            continue
        reference = match.group(1)
        if reference.startswith(("./", "docker://")):
            continue
        if not ACTION_RE.fullmatch(reference):
            ERRORS.append(
                f"{path.relative_to(ROOT)}:{index + 1}: external action is not pinned to a full commit SHA ({reference})"
            )
        if reference.startswith("actions/checkout@"):
            starts = [item for item in step_starts if item <= index]
            if not starts:
                ERRORS.append(
                    f"{path.relative_to(ROOT)}:{index + 1}: checkout must be inside a named workflow step"
                )
                continue
            step_start = starts[-1]
            next_steps = [item for item in step_starts if item > step_start]
            step_end = next_steps[0] if next_steps else len(lines)
            step_block = lines[step_start:step_end]
            checkout_count = sum(
                1 for entry in step_block
                if re.match(r"^\s+uses:\s*actions/checkout@", entry)
            )
            persist_count = sum(
                1 for entry in step_block
                if re.match(r"^\s+persist-credentials:\s*false\s*$", entry)
            )
            if checkout_count != 1 or persist_count != 1:
                ERRORS.append(
                    f"{path.relative_to(ROOT)}:{index + 1}: each checkout step must have exactly one persist-credentials: false"
                )

claude_path = WORKFLOW_DIR / "claude-api-validation.yml"
if not claude_path.is_file():
    ERRORS.append("claude-api-validation.yml is missing.")
else:
    claude = claude_path.read_text(encoding="utf-8")
    required_fragments = (
        "live_smoke_test:",
        "approve_paid_call:",
        "if: github.ref == 'refs/heads/main' && github.event_name == 'workflow_dispatch' && inputs.live_smoke_test && inputs.approve_paid_call",
        "name: Checkout trusted main branch",
        "ref: main",
        "persist-credentials: false",
        "timeout-minutes: 5",
        "name: Verify Claude API connection",
    )
    for fragment in required_fragments:
        if fragment not in claude:
            ERRORS.append(f"claude-api-validation.yml: required safety control is missing ({fragment})")

    if claude.count("default: false") < 2:
        ERRORS.append("claude-api-validation.yml: both live smoke and paid-call approvals must default to false.")

    secret_line = "ANTHROPIC_API_KEY: ${{ secrets.ANTHROPIC_API_KEY }}"
    if claude.count(secret_line) != 1:
        ERRORS.append("claude-api-validation.yml: the Anthropic secret must be injected exactly once.")
    else:
        secret_index = claude.index(secret_line)
        verify_index = claude.index("name: Verify Claude API connection")
        live_index = claude.index("live-smoke-test:")
        unit_tests = claude[claude.index("unit-tests:"):live_index]
        if secret_index < verify_index or secret_index < live_index:
            ERRORS.append("claude-api-validation.yml: the Anthropic secret must be scoped to the final live verification step.")
        if secret_line in unit_tests:
            ERRORS.append("claude-api-validation.yml: unit-test job must never receive the Anthropic secret.")

    if "permissions:\n  contents: read" not in claude:
        ERRORS.append("claude-api-validation.yml: workflow permissions must remain contents: read.")

if ERRORS:
    print("Workflow security validation failed:")
    for error in ERRORS:
        print(f" - {error}")
    sys.exit(1)

print(
    f"Workflow security validation passed: {len(workflow_files)} workflows, "
    "immutable external Actions, isolated checkout credentials, and protected Claude live-smoke approvals."
)

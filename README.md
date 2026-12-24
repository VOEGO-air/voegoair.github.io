# VOEGO AIR — site oficial

Este repositório contém o site estático oficial da VOEGO AIR, publicado pelo **GitHub Pages** da organização.

- **Site:** https://voego-air.github.io/
- **Repositório:** `VOEGO-air/voegoair.github.io`
- **Hospedagem canônica:** GitHub Pages, publicada por `.github/workflows/pages-deploy.yml`.
- **Repositório histórico de engenharia:** `jamesalifhh-cmyk/VOEGO-AIR`, preservado como fonte de histórico, branches e PRs anteriores.

## Conteúdo

- Páginas públicas: início, destinos, viagens, ofertas, conteúdo digital, guias, sobre, privacidade e termos.
- Painel administrativo em `/admin.html`, protegido por Supabase Auth, papel em `app_metadata` e MFA TOTP/AAL2.
- CMS Supabase para destinos, artigos, ofertas e configurações públicas, com leitura sujeita a RLS.
- PWA com manifesto e service worker para a estrutura offline pública.
- Extensão do navegador em `extension/`.
- Cliente Claude isolado em `agent-runtime-claude/`; o smoke test real da API é separado dos testes com mocks.

## Desenvolvimento e validação

Os validadores de site e workflows estão em `scripts/`:

- `python scripts/validate_site.py` — referências locais, SEO, acessibilidade estrutural, sitemap, robots.txt e PWA.
- `python scripts/validate_workflows.py` — hashes imutáveis das Actions, checkout sem persistência de credenciais e gates do smoke test pago da API Claude.

As Actions externas são fixadas em commits SHA oficiais, e os workflows mantêm permissões mínimas. O smoke test real da API Anthropic é manual, restrito a `main`, desativado por padrão e exige duas aprovações independentes: solicitação do teste e autorização explícita de uso pago. A credencial só é fornecida à etapa final e não é persistida pelo checkout.

## Supabase e administração

O painel usa a chave publishable/anon no navegador, protegida por RLS. Nunca colocar `service_role`, chaves de fornecedores, tokens de pagamento ou credenciais privadas em arquivos públicos.

Consulte [ADMIN_SETUP.md](./ADMIN_SETUP.md) para preparar a conta administrativa, o segundo fator TOTP e o redirect de recuperação. A URL esperada no Auth é `https://voego-air.github.io/admin.html`; sua presença na allowlist precisa ser confirmada no Supabase Dashboard. O status observado também indica que Leaked Password Protection está pendente por requisito de plano Pro ou superior.

## Arquivos auxiliares de hospedagem

`vercel.json`, `netlify.toml`, `wrangler.jsonc`, `_headers` e `_redirects` são configurações para provedores alternativos. Eles não alteram o fluxo principal do GitHub Pages; em particular, não se deve presumir que GitHub Pages aplique as regras de headers ou redirects específicas de Netlify/Vercel.

## Estado do fluxo de trabalho

As alterações de segurança em andamento ficam em branches e pull requests draft até revisão e integração autorizadas. O repositório oficial mantém seu próprio histórico. Não executar chamadas pagas, reservas, pagamentos, publicação externa ou alterações de produção sem aprovação explícita.

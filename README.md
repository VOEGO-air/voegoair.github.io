# VOEGO AIR

Organization GitHub Pages destination: https://voego-air.github.io/ (repository: VOEGO-air/voegoair.github.io).

Source project: jamesalifhh-cmyk/VOEGO-AIR, main branch. The source repository remains untouched as the recovery copy and retains its history, branches, pull requests, and project work.

This repository will receive the website snapshot and root-path adjustments needed for the organization Pages site. This file is only a migration marker; website files and deployment configuration are not yet migrated.

## Segurança dos workflows

As GitHub Actions usadas pelo site, extensão e runtime Claude estão fixadas em commits SHA oficiais, em vez de depender de tags móveis. O fluxo de validação verifica essas referências. O smoke test real da API Anthropic é manual, restrito à branch `main`, desativado por padrão e exige duas confirmações independentes: solicitação do smoke test e aprovação explícita de chamada paga. A credencial é injetada somente na última etapa e não é persistida pelo checkout. Nenhum teste real ou chamada paga foi executado nesta atualização.

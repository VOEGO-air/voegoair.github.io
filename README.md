# VOEGO AIR

Plataforma independente de inspiração, planejamento e descoberta de oportunidades de viagem.

- **Site:** https://voego-air.github.io/
- **Repositório:** https://github.com/VOEGO-air/voegoair.github.io
- **Branch de produção:** `main`
- **Hospedagem principal:** GitHub Pages

## Visão geral

O site é uma aplicação estática responsiva, em português, com páginas públicas, recursos de Progressive Web App (PWA), conteúdo dinâmico via Supabase e um painel administrativo protegido por autenticação e políticas RLS.

### Páginas públicas

- `index.html` — página inicial, pesquisa e conteúdo em destaque.
- `destinos.html` — destinos e inspiração.
- `viagens.html` — serviços e checklist de planejamento.
- `ofertas.html` — oportunidades e recomendações.
- `digital.html` — ferramentas digitais.
- `guias.html` — guias e conteúdos.
- `sobre.html` — informações institucionais.
- `privacidade.html` e `termos.html` — informações legais.
- `404.html` — página de rota não encontrada.

O painel administrativo fica em `admin.html`. As instruções de provisionamento do primeiro administrador estão em [ADMIN_SETUP.md](ADMIN_SETUP.md).

## Arquitetura e diretórios

| Caminho | Responsabilidade |
| --- | --- |
| `assets/` | Identidade visual e recursos estáticos. |
| `scripts/validate_site.py` | Validação de HTML, acessibilidade, SEO, sitemap, manifest e PWA. |
| `scripts/validate_workflows.py` | Verifica SHAs imutáveis das Actions, checkout sem persistência de credenciais e gates de smoke test pago. |
| `.github/workflows/` | Validação contínua, deploy Pages e verificações específicas. |
| `extension/` | Extensão de navegador e empacotamento. |
| `agent-runtime-claude/` | Cliente Claude isolado, testes unitários e smoke test opcional. |
| `service-worker.js` | Cache do app shell e comportamento offline. |
| `manifest.webmanifest` | Metadados de instalação do PWA. |
| `sitemap.xml` e `robots.txt` | Descoberta e indexação das páginas públicas. |

## Desenvolvimento e validação

Requisitos para as verificações locais: Python 3.12 ou superior; Node.js 22 para os testes do runtime Claude.

Validar o site estático:

```bash
python scripts/validate_site.py
```

Validar e empacotar a extensão:

```bash
python -m json.tool extension/manifest.json > /dev/null
node --check extension/popup.js
python extension/tools/build.py
```

Executar os testes unitários do runtime Claude:

```bash
cd agent-runtime-claude
npm test
```

## Integração contínua e publicação

- **Site quality checks:** executa `scripts/validate_site.py` em pushes para `main` e em pull requests direcionados a `main`.
- **GitHub Pages:** publica o conteúdo estático em pushes para `main`; também pode ser executado manualmente.
- **Extension quality and package:** valida o manifesto e o JavaScript e gera um artefato ZIP.
- **Claude API validation:** executa testes unitários em alterações do runtime. O smoke test real da API é manual, restrito à `main`, desativado por padrão e exige confirmações independentes de execução e custo; o segredo só é injetado na etapa final.

A branch `main` é a fonte da publicação. Faça alterações em branches separadas e use pull requests para revisão.

## Segurança e operação

- Nunca coloque chaves privadas, tokens ou a chave Supabase `service_role` no frontend.
- A chave publishable/anon do Supabase é pública por definição; o acesso aos dados deve continuar protegido por RLS.
- O painel deve continuar exigindo `app_metadata.role = admin`.
- Links externos de parceiros devem usar URLs oficiais e ser identificados quando forem afiliados.
- Não execute smoke tests pagos, operações destrutivas, merges ou publicações manuais sem a autorização necessária.

## Estado atual

Consulte [PROJECT-STATUS.md](PROJECT-STATUS.md) para o commit de produção, evidências recentes de CI/deploy, pendências e critérios de continuidade.

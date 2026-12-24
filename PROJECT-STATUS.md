# Estado do projeto — VOEGO AIR

**Última revisão:** 24/12/2026  
**Repositório:** [VOEGO-air/voegoair.github.io](https://github.com/VOEGO-air/voegoair.github.io)  
**Site configurado:** https://voego-air.github.io/  
**Branch de produção:** `main`

## Situação atual

**Publicação confirmada pelo GitHub Actions**

A branch `main` está no commit `350eb5cbc363861b626e2289a9f12777909afead`, que integrou a correção de canonical, Open Graph e Schema.org nas oito páginas internas. O workflow do GitHub Pages concluiu com sucesso nesse mesmo commit.

A confirmação acima se refere ao resultado do workflow de publicação. A abertura HTTP do domínio não pôde ser validada nesta sessão porque o ambiente de execução não conseguiu resolver o DNS do endereço; isso não é evidência de indisponibilidade do site.

## Evidências verificadas

| Verificação | Resultado | Evidência |
| --- | --- | --- |
| PR #1 — alinhamento do domínio SEO | Integrado | [PR #1](https://github.com/VOEGO-air/voegoair.github.io/pull/1), merge commit `350eb5cbc363861b626e2289a9f12777909afead`. |
| Validação do site na `main` | Sucesso | [Workflow #51641815468](https://github.com/VOEGO-air/voegoair.github.io/actions/runs/51641815468), todos os passos do job concluídos. |
| Deploy do GitHub Pages na `main` | Sucesso | [Workflow #51641815437](https://github.com/VOEGO-air/voegoair.github.io/actions/runs/51641815437), build e deploy concluídos. |
| Validação da branch de correção | Sucesso | [Workflow #51641378197](https://github.com/VOEGO-air/voegoair.github.io/actions/runs/51641378197). |
| Pull requests em revisão | 5 drafts | [PR #2 — documentação](https://github.com/VOEGO-air/voegoair.github.io/pull/2), [PR #3 — remoção do selo](https://github.com/VOEGO-air/voegoair.github.io/pull/3), [PR #4 — validador](https://github.com/VOEGO-air/voegoair.github.io/pull/4), [PR #5 — links oficiais da extensão](https://github.com/VOEGO-air/voegoair.github.io/pull/5) e [PR #6 — segurança de workflows e recuperação](https://github.com/VOEGO-air/voegoair.github.io/pull/6); todas permanecem draft. |
| Branches identificadas | 7 | `main`, `fix/seo-canonical-new-domain`, `docs/project-status-and-readme`, `fix/remove-homepage-maintenance-stamp`, `test/validate-anchor-and-email-links`, `fix/extension-official-domain` e `security/pin-actions-and-gate-live-smoke`; todas preservadas. |
| `PROJECT-STATUS.md` | Criado nesta alteração | Este arquivo. |

## Estrutura funcional identificada

- Páginas públicas: início, destinos, viagens, ofertas, VOEGO Digital, guias, sobre, privacidade e termos.
- Painel administrativo em `admin.html`, com Supabase Auth e verificação de papel administrativo.
- Conteúdo público carregado do Supabase, incluindo destinos, ofertas, artigos e configurações.
- PWA com manifest e service worker.
- Extensão de navegador em `extension/`.
- Runtime Claude em `agent-runtime-claude/`, com testes unitários e smoke test pago opcional.
- Validador estático em `scripts/validate_site.py`.

## Revisão do arquivo enviado — VOEGO-AIR-2.0.zip

O ZIP original continha apenas `index.html` e `README.txt`. Foi tratado como protótipo independente, não como substituição automática da homepage em produção.

Na primeira auditoria foram encontrados links de privacidade/termos sem destino, um link de contato sem endereço e formulários demonstrativos. Foi preparada uma cópia revisada, sem alterar a produção:
- Links de privacidade e termos agora apontam para as páginas oficiais já publicadas.
- Contato utiliza o endereço público já cadastrado pela VOEGO AIR.
- Incluído `validate_prototype.py`, verificador local de IDs, âncoras, imagens sem alt e links de e-mail vazios.
- README atualizado para explicar como testar e quais recursos permanecem demonstrativos.
- Validação local aprovada; os formulários ainda não consultam serviços nem armazenam inscrições.

**Artefato revisado:** `VOEGO-AIR-2.0-REVISAO.zip`, preparado nesta sessão. A proposta continua independente e não foi publicada. A homepage atual mantém suas integrações e fluxos existentes.

## Correção de experiência em revisão

A homepage da `main` ainda exibe o texto “MANUTENÇÃO” sobre o título principal. A auditoria identificou que o validador anterior não cobria esse elemento. A correção está no [PR #3](https://github.com/VOEGO-air/voegoair.github.io/pull/3): remove o selo e seus estilos, além de adicionar uma verificação de regressão. O workflow de qualidade passou no [run 51642561557](https://github.com/VOEGO-air/voegoair.github.io/actions/runs/51642561557). A alteração permanece em draft e ainda não foi integrada à `main`.

## Ampliação do validador em revisão

O [PR #4](https://github.com/VOEGO-air/voegoair.github.io/pull/4) acrescenta verificações para âncoras internas sem destino e links `mailto:` sem destinatário. O workflow passou no [run 51642826701](https://github.com/VOEGO-air/voegoair.github.io/actions/runs/51642826701). A mudança permanece em draft, sem alterar a `main`.

## Correção da extensão em revisão

A auditoria encontrou referências ao domínio antigo `voego-air.vercel.app` nos atalhos da extensão, na política de privacidade da extensão e nos textos da loja. O [PR #5](https://github.com/VOEGO-air/voegoair.github.io/pull/5) atualiza esses endereços para `https://voego-air.github.io/`, corrige também o redirecionamento de recuperação de senha do painel administrativo para o host atual e adiciona verificações para impedir regressões. O workflow de qualidade do site passou no [run 51644792279](https://github.com/VOEGO-air/voegoair.github.io/actions/runs/51644792279) e o pacote da extensão passou no [run 51644792226](https://github.com/VOEGO-air/voegoair.github.io/actions/runs/51644792226). Ainda é necessário confirmar que o domínio GitHub Pages está autorizado na lista de URLs de redirecionamento do Supabase Auth; essa configuração não foi alterada nesta etapa. O PR permanece em draft e não foi integrado.

## Auditoria do Supabase — leitura somente

- Projeto `iktcdnqwpkurwnmodfqc`: estado `ACTIVE_HEALTHY`, região `sa-east-1`.
- As cinco tabelas públicas identificadas estão com RLS habilitado.
- As políticas de conteúdo permitem leitura pública apenas de registros publicados; operações de escrita exigem `app_metadata.role = admin` e nível de autenticação `aal2`.
- A tabela `newsletter_subscribers` permite inserção pública somente com consentimento verdadeiro e não possui política pública de leitura.
- Dados publicados encontrados: 4 destinos, 3 artigos e 0 ofertas. Não criar ofertas fictícias para preencher a página.
- **Alerta de segurança pendente:** o Supabase reporta `Leaked Password Protection Disabled` (warning). A ativação deve ser feita nas configurações de autenticação do Supabase, com validação do fluxo de login administrativo; não foi alterada nesta auditoria.

## Compatibilidade de hospedagem — GitHub Pages

A revisão dos arquivos de infraestrutura da branch `main` identificou uma diferença importante entre os provedores:

- O workflow `.github/workflows/pages-deploy.yml` publica os arquivos estáticos diretamente no GitHub Pages.
- O arquivo `_headers` contém cabeçalhos de segurança, mas esse formato não é aplicado pelo GitHub Pages. Portanto, não considerar HSTS, X-Frame-Options, X-Content-Type-Options, Referrer-Policy ou Permissions-Policy como ativos na hospedagem atual apenas porque estão declarados nesse arquivo.
- O arquivo `_redirects` contém rotas curtas como `/destinos` e `/admin`, mas esse formato também não é processado pelo GitHub Pages.
- `vercel.json` e `wrangler.jsonc` são configurações específicas de outros provedores e não alteram o comportamento do deploy GitHub Pages.
- Auditoria das 13 páginas HTML da `main`: não foram encontrados links internos usando as rotas curtas declaradas em `_redirects`; os links observados apontam para arquivos HTML explícitos. Assim, não há evidência de quebra de navegação atual causada por essas regras inativas.

**Risco e tratamento:** a ausência de cabeçalhos HTTP configuráveis no GitHub Pages reduz as proteções de transporte e enquadramento que estavam descritas nos arquivos de configuração, mas não efetivamente entregues pelo host. Não foi feita alteração de hospedagem nem adicionado proxy/CDN. Manter os links públicos em caminhos explícitos `.html` e tratar os cabeçalhos como pendência de arquitetura, a ser resolvida somente com decisão de hospedagem e validação própria. Não migrar para Vercel ou outro provedor automaticamente.

**Evidências consultadas:** `.github/workflows/pages-deploy.yml`, `_headers`, `_redirects`, `vercel.json`, `wrangler.jsonc`, `robots.txt`, `sitemap.xml` e 13 páginas HTML na `main`. A limitação de cabeçalhos personalizados é corroborada pela [resposta de um engenheiro do GitHub na discussão sobre HTTP headers em Pages](https://github.com/orgs/community/discussions/54257); a ausência de reescritas é compatível com a [discussão sobre suporte a SPA no GitHub Pages](https://github.com/orgs/community/discussions/148618). O GitHub documenta a disponibilidade de HTTPS e seu redirecionamento transparente em [Securing your GitHub Pages site with HTTPS](https://docs.github.com/en/pages/getting-started-with-github-pages/securing-your-github-pages-site-with-https). A inspeção foi somente leitura; nenhuma configuração de produção foi modificada.

A consulta de segurança somente leitura do Supabase foi repetida em 24/12/2026: o check concluiu com status `complete` e manteve o aviso `auth_leaked_password_protection` (`warning`). A configuração permanece sem alteração. As ferramentas Supabase disponíveis nesta sessão não expõem leitura da allowlist de redirect URLs do Auth; portanto, a autorização de `https://voego-air.github.io/admin.html` continua não verificada.

## Pendências de configuração Auth registradas

A documentação operacional em `ADMIN_SETUP.md` agora descreve os passos necessários para:
- definir `https://voego-air.github.io` como Site URL do Supabase Auth;
- autorizar `https://voego-air.github.io/admin.html` na allowlist de Redirect URLs;
- ativar Leaked Password Protection, caso o plano contratado ofereça o recurso (a documentação Supabase indica Pro ou superior), e validar login/recuperação depois.

**Estado permanece pendente:** não foi possível ler nem alterar a configuração Auth pelo conjunto de ferramentas disponível. O alerta `auth_leaked_password_protection` continua aberto. Nenhuma configuração foi presumida como corrigida.

## Próximas tarefas prioritárias

1. **Revisão dos PRs #2, #3, #4 e #5:** permanecem em rascunho e não foram integrados. As validações estão aprovadas nos commits verificados; qualquer merge continua dependendo de autorização.
2. **Verificação externa do domínio:** repetir a checagem HTTP do site e do sitemap em um ambiente com resolução DNS disponível; registrar status HTTP e conteúdo servido.
3. **Revisão do protótipo visual 2.0:** decidir a integração visual por componentes/seções, sem remover as funcionalidades da homepage atual; corrigir destinos de links, contato, busca e newsletter antes de liberar.
4. **Supabase:** testar consultas públicas, autenticação administrativa e políticas RLS em condições reais, sem expor credenciais ou dados privados.
5. **Parceiros e afiliados:** inserir apenas links oficiais fornecidos e conferir a identificação de conteúdo afiliado; não inventar preços, disponibilidade ou comissões.
6. **Qualidade contínua:** ampliar as verificações de referências e âncoras, revisar acessibilidade em dispositivos móveis e manter os workflows verdes.

## Limites operacionais

- Não fazer merge de novos pull requests sem autorização.
- Não realizar publicação manual ou alterar configurações de produção sem autorização.
- Não executar chamadas pagas à API Claude sem autorização expressa.
- Não remover repositórios, branches ou histórico antigo.
- Não declarar uma verificação concluída sem evidência reproduzível.

## Histórico recente

- **24/12/2026:** PR #1 integrado; oito páginas internas passaram a utilizar o domínio oficial `https://voego-air.github.io/` em canonical, Open Graph e Schema.org.
- **24/12/2026:** validação e deploy do GitHub Pages concluídos com sucesso no commit `350eb5c`.
- **24/12/2026:** auditoria inicial do protótipo `VOEGO-AIR-2.0.zip`; protótipo preservado como referência, sem substituir a homepage em produção.


## Correção de segurança do painel e workflows — PR #6

A PR #6 adiciona a correção do redirect de recuperação do painel para `https://voego-air.github.io/admin.html`, documenta o Site URL e a Redirect URL separados e protege o smoke test pago da Anthropic. As Actions externas são fixadas em SHAs imutáveis; checkouts não persistem credenciais; o novo `scripts/validate_workflows.py` verifica essas condições e os gates do smoke test.

**Evidências da branch PR #6 (head `853ce2f9f0e57d8e19f65a3d3778c486c93f1ef6`):**
- Site quality checks — run [51652353157](https://github.com/VOEGO-air/voegoair.github.io/actions/runs/51652353157): sucesso.
- Extension quality and package — run [51652353154](https://github.com/VOEGO-air/voegoair.github.io/actions/runs/51652353154): sucesso.
- Claude API validation — run [51652353164](https://github.com/VOEGO-air/voegoair.github.io/actions/runs/51652353164): testes unitários passaram; smoke test real ficou ignorado.

Esses checks validam a branch isoladamente, não a integração. A allowlist real de Redirect URLs ainda precisa ser confirmada no Supabase Dashboard; Leaked Password Protection continua pendente por requisito de plano Pro ou superior. Nenhuma chamada paga, alteração Auth, merge ou publicação foi feita.


## Verificação consolidada de segurança das branches oficiais — 24/12/2026

| PR | Head atual | Workflows | Checkouts isolados | Actions externas |
|---|---|---:|---:|---|
| #2 | `8a37aed4a5511b84af53564cff0e828e804c84d7` | 4 | 5/5 | Todas pinadas em SHA de 40 caracteres |
| #3 | `0b1dadbe0fa9b8bf8bb82757ac0a31137e5b38bc` | 4 | 5/5 | Todas pinadas em SHA de 40 caracteres |
| #4 | `af3ad2ee97b8920b6bdcc3d3c400f741836bd2bf` | 4 | 5/5 | Todas pinadas em SHA de 40 caracteres |
| #5 | `db7d4957d50f4f1047ed29982e534f1d70cc9e3c` | 4 | 5/5 | Todas pinadas em SHA de 40 caracteres |
| #6 | `853ce2f9f0e57d8e19f65a3d3778c486c93f1ef6` | 4 | 5/5 | Todas pinadas em SHA de 40 caracteres |

Todas as cinco branches possuem:
- `claude-api-validation.yml` restrito à branch `main`, com aprovações independentes para smoke test e custo; os dois inputs começam false.
- `scripts/validate_workflows.py` conectado ao workflow `site-quality.yml`.
- `persist-credentials: false` exatamente uma vez em cada checkout.
- Nenhuma referência externa de Action sem SHA completo.

A conferência foi feita por leitura dos arquivos GitHub. Ela não executa o validador nem substitui CI. Os commits descritos ainda aguardam CI após a propagação do baseline de segurança; nenhuma PR foi mesclada.


## Validação estática individual dos checkouts — 24/12/2026

O verificador `scripts/validate_workflows.py` foi fortalecido para não apenas encontrar a opção de isolamento nas linhas próximas, mas contar no bloco de cada passo se há exatamente um checkout e exatamente uma entrada `persist-credentials: false`. Ausência, repetição ou checkout fora de um passo nomeado geram falha. A regra continua exigindo SHA completo de 40 caracteres em todas as Actions externas.

A nova versão do validador foi propagada para as cinco branches #2–#6. Ela ainda não foi executada em CI; a conferência atual foi somente estrutural por leitura dos YAMLs e não substitui testes.

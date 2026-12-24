# Configuração do primeiro administrador — VOEGO AIR

O painel administrativo oficial está em https://voego-air.github.io/admin.html. O acesso usa Supabase Auth, papel administrativo em `app_metadata.role = admin` e autenticação multifator TOTP com nível de garantia `aal2`. O navegador não recebe a chave `service_role`.

## 1. Preparar o Supabase Auth

1. Abra o projeto `iktcdnqwpkurwnmodfqc` no Supabase.
2. Em **Authentication → URL Configuration**, configure o Site URL como `https://voego-air.github.io/`.
3. Na lista de Redirect URLs autorizados, inclua a entrada exata `https://voego-air.github.io/admin.html` (sem curingas amplos).
4. A configuração de allowlist não foi verificada pela auditoria conectada; não considere este item concluído até conferir o Dashboard.
5. A proteção contra senhas vazadas está desativada no projeto atualmente observado. O Supabase informa que esse recurso requer plano Pro ou superior. Não há upgrade nem habilitação nesta alteração; essa pendência exige aprovação de custo e configuração no painel.

## 2. Criar a conta administrativa

1. Em **Authentication → Users**, convide ou crie a conta que será usada pelo administrador.
2. Depois que a conta aparecer na lista, promova somente o endereço de e-mail exato pretendido. No SQL Editor, substitua o marcador pelo e-mail em minúsculas:
   
   ```sql
   update auth.users
   set raw_app_meta_data =
     coalesce(raw_app_meta_data, '{}'::jsonb) || '{"role":"admin"}'::jsonb
   where email = lower('SEU_EMAIL_AQUI');
   ```

3. Confirme que a atualização afetou somente a conta esperada. Não use `user_metadata` para autorização; o painel e as políticas verificam `app_metadata`.
4. Acesse https://voego-air.github.io/admin.html, faça login e conclua o cadastro TOTP no aplicativo autenticador.
5. Em sessões seguintes, informe o código TOTP quando o painel solicitar o segundo fator. As operações protegidas por RLS exigem `aal2`; login somente com senha não libera o painel.

## 3. Recuperação de senha

O formulário de recuperação envia o link com `redirectTo=https://voego-air.github.io/admin.html` em produção. Esse endereço precisa estar na lista exata de Redirect URLs autorizados no Supabase Auth. O fluxo de recuperação usa a mesma página, permite atualizar a senha e encerra a sessão após a troca.

## 4. O que o painel administra

- **Destinos:** título, slug, país, região, resumo, descrição, imagem, destaque e publicação.
- **Ofertas:** categoria, parceiro, resumo, link externo, indicação de afiliado, destaque e publicação.
- **Artigos:** categoria, resumo, conteúdo, imagem, tempo de leitura e publicação.

Rascunhos não são exibidos aos visitantes. Não coloque senhas, chaves secretas, dados de cartão ou credenciais de parceiros nos campos de conteúdo.

## 5. Controles de segurança

- A chave publishable/anon usada no navegador é pública por definição e permanece sujeita às políticas RLS.
- A chave `service_role` não é incluída no site nem no painel.
- O painel exige papel administrativo em `app_metadata` e MFA TOTP/AAL2.
- As tabelas de conteúdo permanecem protegidas por RLS.
- A lista de Redirect URLs deve usar entradas específicas, não curingas amplos.
- Não habilite permissões, recursos pagos ou integrações externas sem autorização e revisão.

## Estado operacional

A correção do redirect do site foi preparada nesta branch para substituir o antigo domínio Vercel pelo domínio oficial GitHub Pages. A allowlist real do Supabase Auth, o upgrade para Leaked Password Protection e a MFA de uma conta administrativa real ainda precisam ser confirmados no ambiente pelo responsável. Nenhuma configuração Auth foi alterada nesta mudança.

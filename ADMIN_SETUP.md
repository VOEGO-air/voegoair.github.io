# Configuração do primeiro administrador — VOEGO AIR

O painel administrativo está em `/admin.html`. O acesso é protegido pelo Supabase Auth e pelas políticas RLS existentes: somente usuários com `app_metadata.role = admin` podem gerenciar conteúdo.

## Criar a conta administrativa

1. No Supabase, abra o projeto `iktcdnqwpkurwnmodfqc`.
2. Acesse **Authentication → Users** e crie/invite o e-mail que será usado pelo administrador.
3. Depois que a conta aparecer na lista, abra **SQL Editor** e execute o comando abaixo, substituindo o e-mail pelo e-mail exato da conta:

```sql
update auth.users
set raw_app_meta_data =
  coalesce(raw_app_meta_data, '{}'::jsonb) || '{"role":"admin"}'::jsonb
where email = lower('SEU_EMAIL_AQUI');
```

4. Faça login em `/admin.html` com esse e-mail e a senha criada. Se já estava conectado antes da promoção, saia e entre novamente para renovar o token.

## O que o painel administra

- **Destinos:** título, slug, país, região, resumo, descrição, imagem, destaque e publicação.
- **Ofertas:** categoria, parceiro, resumo, link externo, indicação de afiliado, destaque e publicação.
- **Artigos:** categoria, resumo, conteúdo, imagem, tempo de leitura e publicação.

Rascunhos não são exibidos aos visitantes. Não coloque senhas, chaves secretas ou credenciais de parceiros nos campos de conteúdo.

## Segurança

- A chave publishable/anon usada no navegador é pública por definição.
- A chave `service_role` não é incluída no site nem no painel.
- O painel valida a função administrativa no `app_metadata`, que não pode ser alterado pelo próprio usuário pelo fluxo normal de perfil.
- As tabelas de conteúdo permanecem protegidas por RLS.

## Configuração obrigatória do Supabase Auth

Antes de usar recuperação de senha no domínio oficial:

1. No Supabase Dashboard, abra **Authentication → URL Configuration**.
2. Defina **Site URL** como `https://voego-air.github.io`.
3. Em **Redirect URLs**, inclua exatamente `https://voego-air.github.io/admin.html`.
4. Salve e confirme que o endereço não contém o domínio Vercel antigo.
5. Faça um teste controlado de recuperação com a conta administrativa e confirme que o link retorna ao formulário de redefinição em `admin.html`.

O código do painel solicita o retorno para `admin.html` no host atual. O Supabase ainda precisa autorizar esse destino na allowlist; alterar o código não altera a configuração do Auth.

### Proteção contra senhas vazadas

O alerta `auth_leaked_password_protection` foi observado na auditoria do projeto. A proteção deve ser ativada em **Authentication → Sign In / Providers → Email**, na opção de proteção contra senhas vazadas, se disponível no plano contratado. A documentação atual do Supabase informa que esse recurso requer plano Pro ou superior.

Não considerar o alerta resolvido até que a opção esteja ativa e a configuração seja confirmada no Dashboard. A ativação deve ser seguida de uma verificação do fluxo de login e redefinição de senha. Não inserir tokens administrativos ou chaves secretas em arquivos do repositório.

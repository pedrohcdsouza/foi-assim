# Foi Assim

Jogo de mistério para o celular. Um jogador lê o verso da carta; os outros só conhecem a frente e descobrem o que aconteceu com perguntas de sim ou não.

Toque no selo de cera para ver o verso e toque de novo para esconder. As velas e as dicas ficam no verso.

## Rodar

```bash
npm install
npm run dev
```

Sem nenhuma configuração, o jogo abre no modo beta.

## Modos

| | Beta | Release |
|---|---|---|
| Cartas | 4 fixas, em ciclo | baralho do banco, sem repetição |
| Login | não | com Google |
| IA | desligada | cria até 5 cartas quando restam 2 |
| Progresso | neste navegador | na conta do jogador |

O modo vem da variável `FOI_ASSIM_MODO` (`beta` ou `release`).

## Ligar o release

O projeto `foi-assim` já existe no Supabase, com as migrações de `supabase/migrations` aplicadas.

1. No Google Cloud, crie um ID do cliente OAuth do tipo "Aplicativo da Web". Em URIs de redirecionamento autorizados, use `https://pjtbjaleebfuxwhbmnmq.supabase.co/auth/v1/callback`.
2. No Supabase, em Authentication > Providers, ative o Google com esse ID e a chave secreta. Desative o login por e-mail.
3. Em Authentication > URL Configuration, use `https://foiassim.pedrohcdsouza.com.br` como Site URL e libere `https://foiassim.pedrohcdsouza.com.br/auth/confirmar`.
4. Na Vercel, preencha `SUPABASE_SECRET_KEY` (Supabase, Project Settings > API Keys) e mude `FOI_ASSIM_MODO` para `release`.
5. Para gerar cartas, preencha também `AI_GATEWAY_API_KEY`. Sem ela, o jogo funciona com as cartas que já existem e avisa quando acabam.
6. Publique de novo.

As chaves ficam só no servidor. Nunca envie o arquivo `.env` ao repositório.

## Como uma carta nova é criada

1. **Orçamento.** O banco reserva os tokens do lote. Se o gasto do mês passar de 50% de `IA_ORCAMENTO_TOKENS_MES`, nada é gerado.
2. **Texto.** O Claude escreve 7 candidatas em um formato fixo (`src/ia/esquemas.ts`).
3. **Filtro.** O código descarta título, assinatura ou história parecidos com os de uma carta existente (`src/ia/unicidade.ts`).
4. **Revisão.** Um segundo modelo reprova repetição, furo de lógica, frente que entrega a resposta e tema proibido.
5. **Cena.** O Claude descreve a imagem em dados. O estilo visual é fixo e fica em `src/ia/prompts.ts`.
6. **Imagem.** Um modelo de imagem pinta a cena, porque o Claude não gera imagens.
7. **Banco.** Título e assinatura são únicos. Se algo repetido passar até aqui, o banco recusa.

O orçamento é uma conta do próprio jogo, não o saldo da Vercel. Cada imagem conta como `IA_TOKENS_POR_IMAGEM` tokens. Há ainda um limite de lotes por jogador por dia, e só um lote roda de cada vez.

## Testes

```bash
npm test
npm run typecheck
```

Os testes rodam as migrações em um Postgres local e usam uma IA simulada, sem custo.

## Arte

As cenas do beta foram feitas em 3D com Blender. Os scripts estão em `arte/`.

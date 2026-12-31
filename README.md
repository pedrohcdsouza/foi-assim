# Foi Assim

Jogo de mistério para o celular. Um jogador lê o verso da carta; os outros só conhecem a frente e descobrem o que aconteceu com perguntas de sim ou não.

Segure o selo de cera para ver o verso. Ao soltar, a carta desvira.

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
| Login | não | e-mail e senha |
| IA | desligada | cria até 5 cartas quando restam 2 |
| Progresso | neste navegador | na conta do jogador |

O modo vem da variável `FOI_ASSIM_MODO` (`beta` ou `release`).

## Ligar o release

1. Crie um projeto no Supabase e aplique, em ordem, os arquivos de `supabase/migrations`.
2. Em Authentication > URL Configuration, use o endereço do site e libere `https://SEU-SITE/auth/confirmar**`.
3. Em Authentication > SMTP, configure um servidor de e-mail. O padrão do Supabase envia poucos por hora.
4. Crie uma chave da Vercel AI Gateway. Ela atende ao Claude e ao modelo de imagem.
5. Preencha as variáveis de `.env.example` na hospedagem e mude `FOI_ASSIM_MODO` para `release`.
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

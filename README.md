# Foi Assim

No ar em https://foiassim.pedrohcdsouza.com.br, no modo release, com 24 cartas. Para maiores de 18 anos.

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
| Jogar sem internet | não | sim, com as cartas inéditas guardadas no celular |

O modo vem da variável `FOI_ASSIM_MODO` (`beta` ou `release`).

## Situação atual

- Login com Google e banco funcionando. O projeto `foi-assim` do Supabase tem as migrações de `supabase/migrations` aplicadas.
- A criação automática de cartas está desligada, porque `AI_GATEWAY_API_KEY` não foi preenchida.
- O repositório tem só as 4 cartas do beta. As outras 20 ficam apenas na tabela `cartas`, porque este repositório é público e elas contêm as respostas.

## Jogar sem internet

Com a conta aberta e internet, o celular guarda as páginas, as imagens e as cartas inéditas. O que for jogado offline vai para a conta na próxima abertura com internet.

- `src/jogo/baralho.ts`: cartas e progresso guardados no celular.
- `src/jogo/offline.ts`: páginas, código e imagens.
- `public/sw.js`: entrega tudo quando não há rede.
- `src/app/api/baralho`: recebe as jogadas e devolve as inéditas.

## Sons e efeitos

Os sons são gerados pelo navegador em `src/jogo/sons.ts`, sem arquivos. Os efeitos visuais ficam na seção `efeitos` de `src/app/estilo.css`.

## Configurar o release do zero

Estes passos já foram feitos. Servem para refazer o ambiente.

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

As cenas foram feitas em 3D com Blender. Os scripts estão em `arte/`, e o logo é `arte/logo.png`.

O vídeo de apresentação sai de `arte/video/`: `monta.py` cria a página, `prova.py` mostra alguns quadros, `filma.py` grava as cenas e `som.py` cria a trilha. A pasta de trabalho também precisa de `estilo.css`, das letras, de `inicio.webp`, do logo e das imagens das cartas. A carta "Pontual" existe só no vídeo.

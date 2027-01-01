# Foi Assim: guia para continuar ou criar outro jogo no mesmo padrão

Este repositório é o modelo. Para um jogo novo, copie a estrutura e troque o tema, as regras e a arte. Não altere este projeto ao trabalhar em outro.

## Como o Pedro gosta de trabalhar
- Conversa em português do Brasil, passo a passo: regras e exemplos, depois identidade, depois protótipo, depois publicação.
- Mobile-first. Visual rico e cinematográfico; ilustração plana e simples já foi recusada.
- Textos diretos, fáceis de entender na primeira leitura.
- Ele também joga: não revele respostas nem spoilers na conversa.
- Beta pequeno no ar primeiro. O release fica pronto e é ligado depois.

## Tecnologia
- Next.js (App Router), React e TypeScript, sem biblioteca de componentes. CSS em um arquivo só: `src/app/estilo.css`.
- Supabase para login e banco, Vercel para hospedagem, DNS na Hostinger.
- Um envio para `main` publica em produção.
- Antes de publicar: `npm test`, `npm run typecheck`, `npm run build` e uma conferência no navegador em 390x844 e 360x640.

## Infraestrutura
- Domínio `pedrohcdsouza.com.br` na Hostinger. Cada jogo usa um subdomínio com CNAME para `cname.vercel-dns.com`.
- Na Vercel, o projeto nasce ligado ao repositório. Se for criado antes, solto, a ligação automática falha.
- O repositório precisa ser criado pelo Pedro em github.com/new, vazio.
- O Supabase gratuito permite 2 projetos ativos, e os 2 estão em uso (`delicias-gestao` e `foi-assim`). Não pause nem apague nenhum. Um jogo novo pode começar sem banco ou usar o projeto `foi-assim` com tabelas de prefixo próprio, aproveitando o mesmo login com Google.
- Se usar o mesmo Supabase, acrescente o endereço de retorno do jogo novo em Authentication > URL Configuration, sem trocar o Site URL.
- Chaves ficam só nas variáveis da Vercel. Nunca no código, no chat ou em prints.

## Segurança que todo jogo segue
- Tabelas com RLS e sem acesso para `anon` e `authenticated`. O servidor usa a chave secreta e identifica o jogador pela sessão.
- Funções do banco com `search_path` vazio e execução só para `service_role`.
- POST só aceita pedido vindo do próprio site. Endereço do login vem de `SITE_URL`, nunca do cabeçalho.
- Cabeçalhos de segurança em `next.config.ts`.
- Geração por IA só com reserva de orçamento, um lote por vez e limite por jogador.

## Padrões que valem copiar
- `src/servidor/config.ts`: modos beta e release.
- `src/servidor/supabase.ts` e `src/app/auth/`: login com Google.
- `src/ia/`: saídas estruturadas, estilo fixo no código e barreiras contra repetição.
- `testes/banco.test.ts`: migrações testadas em Postgres local.
- `src/app/page.tsx`: conta, progresso e sair.
- Jogar sem internet: `src/jogo/baralho.ts` (cartas e progresso guardados no celular), `src/jogo/offline.ts` (páginas, código e imagens), `public/sw.js` (entrega offline) e `src/app/api/baralho` (sincroniza). Para testar, desligue o servidor, e não só a rede do navegador.
- `src/jogo/sons.ts`: efeitos sonoros gerados pelo navegador, sem arquivos, com botão de som guardado no aparelho. Efeitos visuais em CSS, na seção `efeitos` de `estilo.css`, desligados para quem pede menos movimento.

## Identidade do Foi Assim
- Petróleo `#0a222c` e `#1c6472`, coral e pêssego `#ff8a5c` e `#ffd9a4`, vinho `#8e2333`, ouro `#e9b071`, marfim `#fdeee0`.
- Gloock nos títulos e Figtree no texto. Moldura dourada, selo de cera e velas.
- Um jogo novo mantém o nível de acabamento, mas tem paleta, letras e símbolo próprios.

## Arte
- Cenas em 3D com Blender via Python (`pip install bpy`), nos scripts de `arte/`. `lib.py` tem materiais, corpos, luz e câmera; `common.py`, as peças reutilizáveis; `post.py`, o acabamento.
- Fluxo: teste em 45% do tamanho, ajuste, versão final em 85% e `post.py`. A imagem final sai em webp, 816x1326.
- Luz quente forte atrás da cena, preenchimento frio na frente, leve neblina, personagens de costas ou em silhueta.

## Cartas
- A imagem ilustra só a frente e nunca entrega a resposta.
- Limites de tamanho e campos em `src/ia/esquemas.ts`; regras de conteúdo em `src/ia/prompts.ts`.
- As cartas publicadas ficam na tabela `cartas`. Consulte os resumos antes de criar outras.
- Som no Safari: o áudio só liga com um toque e pode ficar mudo quando a página sai da tela. Por isso `acordarSom()` em `src/jogo/sons.ts` monta tudo de novo no primeiro toque depois da volta. Toca mesmo no modo silencioso do iPhone. Não tire isso.

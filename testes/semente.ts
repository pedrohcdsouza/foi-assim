import { writeFileSync } from "node:fs";
import cartas from "../src/dados/cartas-beta.json";
import { assinatura, chave } from "../src/ia/unicidade";

const t = (s: string) => `'${s.replaceAll("'", "''")}'`;
const lista = (a: string[]) => `array[${a.map(t).join(", ")}]`;
/** Gera a migração com as 4 cartas do beta, para que as novas sejam comparadas com elas. */
export const sqlSemente = () => `-- Gerado a partir de src/dados/cartas-beta.json (npm run semente). Não edite à mão.
insert into storage.buckets (id, name, public, file_size_limit, allowed_mime_types)
values ('cartas', 'cartas', true, 2097152, array['image/webp']) on conflict (id) do nothing;

insert into public.cartas (titulo, titulo_chave, tipo, dificuldade, frente, resposta, como_foi, fatos, dicas, imagem, imagem_alt, causa, virada, objeto_chave, resumo_unico, assinatura) values
${cartas.map((c) => `(${[t(c.titulo), t(chave(c.titulo)), t(c.tipo), t(c.dificuldade), t(c.frente), t(c.resposta), t(c.comoFoi), lista(c.fatos), lista(c.dicas), t(c.imagem), t(c.imagemAlt), t(c.causa), t(c.virada), t(c.objetoChave), t(c.resumoUnico), t(assinatura(c))].join(", ")})`).join(",\n")};
`;
if (process.env.GRAVAR_SEMENTE) writeFileSync("supabase/migrations/0002_cartas_beta.sql", sqlSemente());

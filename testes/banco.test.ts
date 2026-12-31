import { readFileSync } from "node:fs";
import { PGlite } from "@electric-sql/pglite";
import { beforeEach, describe, expect, it } from "vitest";
import { sqlSemente } from "./semente";

const ANA = "00000000-0000-0000-0000-00000000000a", BIA = "00000000-0000-0000-0000-00000000000b";
let db: PGlite;
const rpc = async (sql: string, p: unknown[]) => (await db.query<{ r: any }>(`select ${sql} r`, p)).rows[0].r;
const estado = (u: string) => rpc("public.fa_estado($1)", [u]);
const proxima = (u: string, c: string | null) => rpc("public.fa_proxima($1,$2)", [u, c]);
const reservar = (u: string, est = 80_000, orc = 1_000_000, lotes = 99) => rpc("public.fa_reservar_geracao($1,$2,$3,$4)", [u, est, orc, lotes]);
const terminar = (tokens: number) => db.query("update public.geracoes set situacao='pronta', tokens_usados=$1, terminada_em=now() where situacao='rodando'", [tokens]);

beforeEach(async () => {
  db = new PGlite();
  await db.exec(`create role anon; create role authenticated; create role service_role bypassrls;
    create schema auth; create table auth.users (id uuid primary key); insert into auth.users values ('${ANA}'), ('${BIA}');
    create schema storage; create table storage.buckets (id text primary key, name text, public boolean, file_size_limit bigint, allowed_mime_types text[]);
    grant usage on schema auth to service_role; grant select on auth.users to service_role;`);
  await db.exec(readFileSync("supabase/migrations/0001_foi_assim.sql", "utf8"));
  await db.exec(readFileSync("supabase/migrations/0002_cartas_beta.sql", "utf8"));
  await db.exec(readFileSync("supabase/migrations/0003_jogar_offline.sql", "utf8"));
  await db.exec("set role service_role");
});

describe("baralho", () => {
  it("vai da carta 1 à última sem repetir e depois avisa que acabou", async () => {
    let e = await estado(ANA); const numeros: number[] = [], sobras: number[] = [];
    while (e.carta) { numeros.push(e.carta.numero); sobras.push(e.restantes); e = await proxima(ANA, e.carta.id); }
    expect(numeros).toEqual([1, 2, 3, 4]); expect(sobras).toEqual([3, 2, 1, 0]);
    expect(e).toMatchObject({ carta: null, restantes: 0, total: 4 });
  });
  it("toque duplo em próxima não pula carta", async () => {
    const c = (await estado(ANA)).carta;
    const a = await proxima(ANA, c.id), b = await proxima(ANA, c.id);
    expect(b.carta.numero).toBe(2); expect(b.carta.id).toBe(a.carta.id);
  });
  it("cada jogador tem o próprio progresso, e carta nova chega a quem já tinha terminado", async () => {
    let e = await estado(ANA); while (e.carta) e = await proxima(ANA, e.carta.id);
    expect((await estado(BIA)).carta.numero).toBe(1);
    await db.exec("insert into public.cartas (titulo,titulo_chave,tipo,dificuldade,frente,resposta,como_foi,fatos,dicas,imagem,imagem_alt,causa,virada,objeto_chave,resumo_unico,assinatura) values ('N','n','azar','facil','f','r','c',array['1','2','3'],array['1','2'],'i','a','queda','outra','x','r','s')");
    expect((await estado(ANA)).carta.titulo).toBe("N");
  });
});

describe("jogar sem internet", () => {
  const sincronizar = (u: string, ids: string[]) => rpc("public.fa_sincronizar($1,$2)", [u, ids]);
  const numeros = (r: any) => r.cartas.map((c: any) => c.numero);
  it("entrega todas as inéditas e recebe várias jogadas de uma vez, fora de ordem", async () => {
    const a = await sincronizar(ANA, []);
    expect(numeros(a)).toEqual([1, 2, 3, 4]); expect(a).toMatchObject({ restantes: 3, total: 4 });
    expect(a.cartas[0]).toEqual((await estado(ANA)).carta);
    const b = await sincronizar(ANA, [a.cartas[2].id, a.cartas[0].id]);
    expect(numeros(b)).toEqual([2, 4]); expect(b.restantes).toBe(1);
    expect(await sincronizar(ANA, [a.cartas[2].id, a.cartas[0].id])).toEqual(b);
    expect(numeros(await sincronizar(BIA, []))).toEqual([1, 2, 3, 4]);
  });
  it("ignora carta que não existe e aceita jogar todas", async () => {
    const ids = (await sincronizar(ANA, [BIA])).cartas.map((c: any) => c.id);
    expect(ids).toHaveLength(4);
    expect(await sincronizar(ANA, ids)).toEqual({ cartas: [], restantes: 0, total: 4 });
  });
});

describe("unicidade no banco", () => {
  it("recusa título ou assinatura repetidos", async () => {
    const copia = (campos: string) => db.query(`insert into public.cartas (titulo,titulo_chave,tipo,dificuldade,frente,resposta,como_foi,fatos,dicas,imagem,imagem_alt,causa,virada,objeto_chave,resumo_unico,assinatura) select titulo,${campos},tipo,dificuldade,frente,resposta,como_foi,fatos,dicas,imagem,imagem_alt,causa,virada,objeto_chave,resumo_unico,${campos === "titulo_chave" ? "'outra'" : "assinatura"} from public.cartas where numero=1`);
    await expect(copia("titulo_chave")).rejects.toMatchObject({ code: "23505" });
    await expect(copia("'outro titulo'")).rejects.toMatchObject({ code: "23505" });
  });
});

describe("orçamento de geração", () => {
  it("libera até 50% e bloqueia o lote que passaria disso", async () => {
    expect((await reservar(ANA)).liberada).toBe(true); await terminar(420_000);
    expect((await reservar(ANA)).liberada).toBe(true); await terminar(80_000);
    expect(await reservar(ANA)).toMatchObject({ liberada: false, motivo: "limite_tokens", gasto: 500_000 });
  });
  it("um lote de cada vez", async () => {
    expect((await reservar(ANA)).liberada).toBe(true);
    expect(await reservar(BIA)).toMatchObject({ liberada: false, motivo: "em_andamento" });
  });
  it("limita lotes por jogador por dia", async () => {
    await reservar(ANA, 1000, 1_000_000, 1); await terminar(1000);
    expect((await reservar(ANA, 1000, 1_000_000, 1)).motivo).toBe("limite_diario");
    expect((await reservar(BIA, 1000, 1_000_000, 1)).liberada).toBe(true);
  });
  it("espera depois de uma falha e cobra a reserva de um lote que travou", async () => {
    await reservar(ANA);
    await db.query("update public.geracoes set criada_em = now() - interval '11 minutes'");
    expect((await reservar(ANA)).motivo).toBe("falhou_ha_pouco");
    expect((await db.query<any>("select situacao, tokens_usados from public.geracoes")).rows[0]).toEqual({ situacao: "falhou", tokens_usados: 80_000 });
  });
  it("orçamento zerado nunca libera", async () => { expect((await reservar(ANA, 1000, 0)).liberada).toBe(false); });
});

describe("acesso", () => {
  it.each(["anon", "authenticated"])("%s não lê cartas nem chama as funções", async (papel) => {
    await db.exec(`reset role; set role ${papel}`);
    for (const t of ["cartas", "baralhos", "cartas_vistas", "geracoes"]) await expect(db.query(`select * from public.${t}`)).rejects.toMatchObject({ code: "42501" });
    await expect(estado(ANA)).rejects.toMatchObject({ code: "42501" });
    await expect(reservar(ANA)).rejects.toMatchObject({ code: "42501" });
    await expect(rpc("public.fa_sincronizar($1,$2)", [ANA, []])).rejects.toMatchObject({ code: "42501" });
  });
  it("a semente está em dia com o JSON", () => { expect(readFileSync("supabase/migrations/0002_cartas_beta.sql", "utf8")).toBe(sqlSemente()); });
});

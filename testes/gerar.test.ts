import { beforeEach, expect, it, vi } from "vitest";
import sharp from "sharp";
import beta from "../src/dados/cartas-beta.json";

const m = vi.hoisted(() => ({ texto: vi.fn(), imagem: vi.fn(), inseridas: [] as any[], geracao: {} as any, removidos: [] as string[], conflito: "" }));
vi.mock("server-only", () => ({}));
vi.mock("ai", () => ({ generateText: m.texto, generateImage: m.imagem, Output: { object: (o: any) => o }, gateway: Object.assign((id: string) => id, { image: (id: string) => id }) }));
vi.mock("../src/servidor/supabase", () => ({ clienteServico: () => ({
  from: (t: string) => t === "cartas"
    ? { select: () => ({ order: () => ({ range: async () => ({ data: beta, error: null }) }) }),
        insert: async (c: any) => c.titulo === m.conflito ? { error: { code: "23505" } } : (m.inseridas.push(c), { error: null }) }
    : { select: () => ({ eq: () => ({ single: async () => ({ data: { tokens_reservados: 80_000 } }) }) }), update: (v: any) => ({ eq: async () => { m.geracao = v; return {}; } }) },
  storage: { from: () => ({ upload: async () => ({ error: null }), remove: async (a: string[]) => { m.removidos.push(...a); }, getPublicUrl: (n: string) => ({ data: { publicUrl: `https://x/${n}` } }) }) },
}) }));
const { gerarLote } = await import("../src/servidor/gerar");

const temas = ["relógio ferrovia neblina", "bolo casamento formiga", "elevador espelho hotel", "drone telhado churrasco", "piano janela mudança", "sino igreja andorinha"];
const causas = ["atropelamento", "alergia", "queda", "eletrocussao", "esmagamento", "tiro"], viradas = ["rotina_quebrada", "vitima_errada", "aviso_ignorado", "tempo_errado", "boa_acao_com_consequencia", "fama_ou_vaidade"];
const candidatas = [{ ...beta[0], titulo: "Viúva Alegre" }, ...temas.map((t, i) => ({ ...beta[0], titulo: `Carta ${i}`, causa: causas[i], virada: viradas[i], objetoChave: t.split(" ")[0], resumoUnico: `${t} história número ${i}` }))];
const nota = (indice: number, mais = {}) => ({ indice, repetida: false, pareceCom: null, logicaFecha: true, frenteEntregaResposta: false, respeitaLimites: true, motivo: "", ...mais });
const cena = { place: "p", timeOfDay: "night", hero: "h", foreground: "f", characters: [], details: ["a", "b", "c"], warmLight: "w", coolLight: "c", mustNotShow: ["x"], altPtBr: "descrição da imagem" };
const png = await sharp({ create: { width: 1152, height: 1872, channels: 3, background: "#123" } }).png().toBuffer();

beforeEach(() => { vi.clearAllMocks(); m.inseridas.length = 0; m.removidos.length = 0; m.conflito = ""; vi.spyOn(console, "error").mockImplementation(() => {});
  m.imagem.mockResolvedValue({ image: { uint8Array: png } });
  m.texto.mockResolvedValueOnce({ usage: { totalTokens: 9000 }, output: { cartas: candidatas } }); });

it("descarta repetidas e reprovadas, cria as demais e soma os tokens", async () => {
  m.conflito = "Carta 5";
  m.texto.mockResolvedValueOnce({ usage: { totalTokens: 3000 }, output: { avaliacoes: [nota(0), nota(1, { repetida: true }), nota(2), nota(3), nota(4), nota(5)] } })
    .mockResolvedValueOnce({ usage: { totalTokens: 2000 }, output: { cenas: Array(5).fill(cena) } });
  await gerarLote("g");
  expect(m.inseridas.map((c) => c.titulo).sort()).toEqual(["Carta 0", "Carta 2", "Carta 3", "Carta 4"]);
  expect(m.removidos).toHaveLength(1);
  expect(m.geracao).toMatchObject({ situacao: "pronta", cartas_criadas: 4, tokens_usados: 9000 + 3000 + 2000 + 5 * 4000 });
});
it("se a IA falhar, registra a falha e cobra a reserva inteira", async () => {
  m.texto.mockRejectedValueOnce(new Error("fora do ar"));
  await gerarLote("g");
  expect(m.inseridas).toHaveLength(0);
  expect(m.geracao).toMatchObject({ situacao: "falhou", erro: "fora do ar", tokens_usados: 80_000 });
});
it("se uma imagem falhar, as outras cartas são salvas", async () => {
  m.texto.mockResolvedValueOnce({ usage: { totalTokens: 1 }, output: { avaliacoes: [0, 1, 2, 3, 4, 5].map((i) => nota(i)) } }).mockResolvedValueOnce({ usage: { totalTokens: 1 }, output: { cenas: Array(5).fill(cena) } });
  m.imagem.mockRejectedValueOnce(new Error("recusada"));
  await gerarLote("g");
  expect(m.inseridas).toHaveLength(4); expect(m.geracao.situacao).toBe("pronta");
});

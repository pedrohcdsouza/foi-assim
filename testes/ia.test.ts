import { describe, expect, it } from "vitest";
import beta from "../src/dados/cartas-beta.json";
import { EsquemaCarta, type CartaGerada, type Cena } from "../src/ia/esquemas";
import { ESTILO, montarPromptImagem, promptLote } from "../src/ia/prompts";
import { filtrarIneditas, motivoRepetida } from "../src/ia/unicidade";

const cartas = beta as unknown as CartaGerada[];
const nova: CartaGerada = { ...cartas[0], titulo: "Hora Certa", causa: "atropelamento", virada: "rotina_quebrada", objetoChave: "relógio",
  resumoUnico: "Operário surdo se guiava pelo relógio atrasado da estação e, no dia do conserto, cruza os trilhos na hora do trem." };

describe("esquema da carta", () => {
  it("aceita as cartas do beta", () => { for (const c of cartas) expect(EsquemaCarta.safeParse(c).error).toBeUndefined(); });
  it("recusa carta incompleta ou longa demais", () => {
    expect(EsquemaCarta.safeParse({ ...nova, fatos: ["só um fato"] }).success).toBe(false);
    expect(EsquemaCarta.safeParse({ ...nova, frente: "x".repeat(131) }).success).toBe(false);
    expect(EsquemaCarta.safeParse({ ...nova, virada: "inventada" }).success).toBe(false);
  });
});

describe("unicidade", () => {
  it("aceita uma história inédita", () => expect(motivoRepetida(nova, cartas)).toBeNull());
  it("recusa título igual com outra grafia", () => expect(motivoRepetida({ ...nova, titulo: "LUTO, profundo!" }, cartas)).toMatch(/título/));
  it("recusa a mesma assinatura com o objeto no plural", () => expect(motivoRepetida({ ...nova, causa: "estrangulamento", virada: "disfarce_desfeito", objetoChave: "As maquiagens" }, cartas)).toMatch(/assinatura/));
  it("recusa a mesma história recontada", () => expect(motivoRepetida({ ...nova, resumoUnico: "No velório, as lágrimas da viúva removem a base que cobria as marcas do marido que ela estrangulou; era maquiadora." }, cartas)).toMatch(/parecida/));
  it("recusa repetição dentro do mesmo lote", () => expect(filtrarIneditas([nova, { ...nova, titulo: "Outro Nome" }], cartas)).toHaveLength(1));
});

describe("prompts", () => {
  it("leva todas as cartas existentes ao escritor", () => { const p = promptLote(7, cartas); for (const c of cartas) expect(p).toContain(c.resumoUnico); });
  it("toda imagem recebe o mesmo padrão visual", () => {
    const cena: Cena = { place: "a flooded library", timeOfDay: "night", hero: "a floating desk", foreground: "wet books", characters: [], details: ["a", "b", "c"], warmLight: "a lamp", coolLight: "the moon", mustNotShow: ["the leak"], altPtBr: "Uma biblioteca alagada" };
    const p = montarPromptImagem(cena);
    for (const regra of Object.values(ESTILO)) expect(p).toContain(regra);
    expect(p).toContain("Must not show: the leak");
  });
});

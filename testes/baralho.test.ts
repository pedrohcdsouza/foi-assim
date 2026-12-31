import { describe, expect, it } from "vitest";
import { juntar, marcar, placar, type Baralho } from "@/jogo/baralho";
import type { Carta } from "@/jogo/tipos";

const c = (id: string) => ({ id }) as Carta;
const b: Baralho = { cartas: [c("1"), c("2"), c("3")], total: 5, jogadas: 2, pendentes: [] };
const ids = (x: Baralho) => x.cartas.map((k) => k.id);

describe("baralho guardado no celular", () => {
  it("concluir tira a carta, soma no placar e não conta duas vezes", () => {
    const d = marcar(marcar(b, "1"), "1");
    expect(ids(d)).toEqual(["2", "3"]); expect(d.pendentes).toEqual(["1"]); expect(placar(d)).toEqual({ jogadas: 3, total: 5 });
  });
  it("carta concluída durante o envio não volta nem se perde", () => {
    const local = marcar(marcar(b, "1"), "2");
    const d = juntar(local, ["1"], { cartas: [c("2"), c("3"), c("4")], total: 6, jogadas: 3 });
    expect(ids(d)).toEqual(["3", "4"]); expect(d.pendentes).toEqual(["2"]); expect(placar(d)).toEqual({ jogadas: 4, total: 6 });
  });
});

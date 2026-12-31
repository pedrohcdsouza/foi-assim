import type { CartaGerada } from "./esquemas";
import type { CartaExistente } from "./prompts";

export const chave = (s: string) =>
  s.normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase().replace(/[^a-z0-9]+/g, " ").trim();

const VAZIAS = new Set("a o as os um uma uns umas de do da dos das em no na nos nas e que se por para com ele ela seu sua ao aos foi era mais sem".split(" "));
/** Raiz aproximada: ignora artigos, ordem e plural, para "a base do marido" bater com "bases dos maridos". */
const palavras = (s: string) => new Set(chave(s).split(" ").filter((p) => p.length > 2 && !VAZIAS.has(p)).map((p) => p.slice(0, 5)));

export const assinatura = (c: { causa: string; virada: string; objetoChave: string }) =>
  [c.causa, c.virada, [...palavras(c.objetoChave)].sort().join("-")].join("|");

export function semelhanca(a: string, b: string) {
  const x = palavras(a), y = palavras(b);
  if (!x.size || !y.size) return 0;
  let comuns = 0;
  for (const p of x) if (y.has(p)) comuns++;
  return comuns / Math.min(x.size, y.size);
}

/** Primeira barreira, barata e sem IA. Depois vêm o revisor e a chave única do banco. */
export function motivoRepetida(c: CartaGerada, outras: CartaExistente[]): string | null {
  for (const o of outras) {
    if (chave(o.titulo) === chave(c.titulo)) return `mesmo título de "${o.titulo}"`;
    if (assinatura(o) === assinatura(c)) return `mesma assinatura de "${o.titulo}"`;
    if (semelhanca(o.resumoUnico, c.resumoUnico) >= 0.6) return `história muito parecida com "${o.titulo}"`;
  }
  return null;
}

export function filtrarIneditas(candidatas: CartaGerada[], existentes: CartaExistente[]) {
  const aceitas: CartaGerada[] = [];
  for (const c of candidatas) if (!motivoRepetida(c, [...existentes, ...aceitas])) aceitas.push(c);
  return aceitas;
}

import type { Carta, RespostaBaralho } from "./tipos";

/** O que fica no celular: cartas inéditas, placar da conta e cartas concluídas que ainda não foram enviadas. */
export type Baralho = RespostaBaralho & { pendentes: string[] };
export type Resultado = { ok: true; baralho: Baralho } | { ok: false; motivo: "internet" | "login" | "erro"; mensagem: string };

const guardado = (jogador: string) => `foi-assim:baralho:${jogador}`;
/** Aviso, dentro da página, de que o baralho guardado mudou. */
export const MUDOU = "foi-assim:baralho";

export function lerBaralho(jogador: string): Baralho | null {
  try {
    const b = JSON.parse(localStorage.getItem(guardado(jogador)) ?? "null");
    return b && Array.isArray(b.cartas) && Array.isArray(b.pendentes) ? b : null;
  } catch { return null; }
}
function gravar(jogador: string, b: Baralho) {
  try { localStorage.setItem(guardado(jogador), JSON.stringify(b)); } catch {}
  dispatchEvent(new Event(MUDOU));
}
export function apagarBaralho(jogador: string) {
  try { localStorage.removeItem(guardado(jogador)); } catch {}
}

export const marcar = (b: Baralho, id: string): Baralho =>
  b.pendentes.includes(id) || !b.cartas.some((c) => c.id === id) ? b
    : { ...b, cartas: b.cartas.filter((c) => c.id !== id), pendentes: [...b.pendentes, id] };

/** A resposta do servidor vale, menos para o que foi concluído enquanto ela não chegava. */
export function juntar(local: Baralho | null, enviadas: string[], r: RespostaBaralho): Baralho {
  const pendentes = (local?.pendentes ?? []).filter((id) => !enviadas.includes(id));
  return { cartas: r.cartas.filter((c: Carta) => !pendentes.includes(c.id)), total: r.total, jogadas: r.jogadas, aviso: r.aviso, pendentes };
}

export const placar = (b: Baralho) => ({ jogadas: b.jogadas + b.pendentes.length, total: b.total });

export function concluirCarta(jogador: string, id: string) {
  const b = lerBaralho(jogador);
  if (b) gravar(jogador, marcar(b, id));
  void sincronizar(jogador);
}

const SEM_INTERNET = "Sem conexão. Confira a internet e tente de novo.";
let emCurso: Promise<Resultado> | null = null;

/** Envia o que falta e busca as inéditas. Um pedido de cada vez. */
export function sincronizar(jogador: string): Promise<Resultado> {
  emCurso ??= enviar(jogador).finally(() => { emCurso = null; });
  return emCurso;
}

async function enviar(jogador: string): Promise<Resultado> {
  for (;;) {
    const jogadas = lerBaralho(jogador)?.pendentes ?? [];
    let r: Response;
    try {
      r = await fetch("/api/baralho", { method: "POST", headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ jogador, jogadas }), signal: AbortSignal.timeout(15_000) });
    } catch { return { ok: false, motivo: "internet", mensagem: SEM_INTERNET }; }
    const dados = await r.json().catch(() => null);
    if (!r.ok || !dados) return { ok: false, motivo: r.status === 401 ? "login" : "erro", mensagem: dados?.erro ?? SEM_INTERNET };
    const baralho = juntar(lerBaralho(jogador), jogadas, dados as RespostaBaralho);
    gravar(jogador, baralho);
    if (!baralho.pendentes.length) return { ok: true, baralho };
  }
}

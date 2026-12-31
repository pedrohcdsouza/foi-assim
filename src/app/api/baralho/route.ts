import { after, NextResponse } from "next/server";
import { z } from "zod";
import type { Carta, RespostaBaralho } from "@/jogo/tipos";
import { config, modo } from "@/servidor/config";
import { gerarLote, reservarGeracao } from "@/servidor/gerar";
import { clienteServico, jogadorAtual } from "@/servidor/supabase";

export const maxDuration = 300;

const Corpo = z.object({ jogador: z.uuid(), jogadas: z.array(z.uuid()).max(1000) });
const semCache = { "Cache-Control": "no-store" };
const erro = (mensagem: string, status: number) => NextResponse.json({ erro: mensagem }, { status, headers: semCache });

/** Recebe as cartas concluídas neste celular e devolve as inéditas, que ficam guardadas para jogar sem internet. */
export async function POST(req: Request) {
  if (modo() !== "release") return erro("Indisponível no beta.", 404);
  // Só aceita pedidos feitos pelo próprio site.
  const origem = req.headers.get("origin");
  if (!origem || new URL(origem).host !== req.headers.get("host")) return erro("Pedido recusado.", 403);
  const jogador = await jogadorAtual();
  if (!jogador) return erro("Entre para jogar.", 401);
  const corpo = Corpo.safeParse(await req.json().catch(() => null));
  if (!corpo.success) return erro("Pedido inválido.", 400);
  // O progresso guardado no celular nunca vai para a conta de outra pessoa.
  if (corpo.data.jogador !== jogador.id) return erro("Outra conta está aberta neste celular. Recarregue a página.", 409);

  const { data, error } = await clienteServico().rpc("fa_sincronizar", { p_user: jogador.id, p_jogadas: corpo.data.jogadas });
  if (error) { console.error("fa_sincronizar", error); return erro("Não foi possível abrir as cartas. Tente de novo.", 500); }
  const { cartas, restantes, total } = data as { cartas: Carta[]; restantes: number; total: number };
  const resposta: RespostaBaralho = { cartas, total, jogadas: total - restantes - (cartas.length ? 1 : 0) };

  if (restantes <= config().gerarQuandoRestarem) {
    const reserva = await reservarGeracao(jogador.id);
    if ("id" in reserva) after(() => gerarLote(reserva.id));
    if (!cartas.length) resposta.aviso = "id" in reserva || reserva.motivo === "em_andamento" ? "gerando" : "sem_cartas";
  }
  return NextResponse.json(resposta, { headers: semCache });
}

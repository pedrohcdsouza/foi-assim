import { after, NextResponse } from "next/server";
import { z } from "zod";
import type { EstadoJogo } from "@/jogo/tipos";
import { config, modo } from "@/servidor/config";
import { gerarLote, reservarGeracao } from "@/servidor/gerar";
import { clienteServico, jogadorAtual } from "@/servidor/supabase";

export const maxDuration = 300;

const Acao = z.discriminatedUnion("acao", [
  z.object({ acao: z.literal("proxima"), atual: z.uuid().nullable() }),
  z.object({ acao: z.literal("embaralhar") }),
]);
const erro = (mensagem: string, status: number) =>
  NextResponse.json({ erro: mensagem }, { status, headers: { "Cache-Control": "no-store" } });

async function responder(funcao: string, args: Record<string, unknown>, userId: string) {
  const { data, error } = await clienteServico().rpc(funcao, { p_user: userId, ...args });
  if (error) { console.error(funcao, error); return erro("Não foi possível abrir a carta. Tente de novo.", 500); }
  const estado = data as EstadoJogo;

  if (estado.restantes <= config().gerarQuandoRestarem) {
    const reserva = await reservarGeracao(userId);
    if ("id" in reserva) after(() => gerarLote(reserva.id));
    if (!estado.carta) estado.aviso = "id" in reserva || reserva.motivo === "em_andamento" ? "gerando" : "sem_cartas";
  }
  return NextResponse.json(estado, { headers: { "Cache-Control": "no-store" } });
}

export async function GET() {
  if (modo() !== "release") return erro("Indisponível no beta.", 404);
  const jogador = await jogadorAtual();
  return jogador ? responder("fa_estado", {}, jogador.id) : erro("Entre para jogar.", 401);
}

export async function POST(req: Request) {
  if (modo() !== "release") return erro("Indisponível no beta.", 404);
  // Só aceita pedidos feitos pelo próprio site.
  const origem = req.headers.get("origin");
  if (!origem || new URL(origem).host !== req.headers.get("host")) return erro("Pedido recusado.", 403);
  const jogador = await jogadorAtual();
  if (!jogador) return erro("Entre para jogar.", 401);
  const corpo = Acao.safeParse(await req.json().catch(() => null));
  if (!corpo.success) return erro("Pedido inválido.", 400);
  return corpo.data.acao === "embaralhar"
    ? responder("fa_embaralhar", {}, jogador.id)
    : responder("fa_proxima", { p_atual: corpo.data.atual }, jogador.id);
}

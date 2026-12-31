import "server-only";
import { generateImage, generateText, gateway, Output } from "ai";
import sharp from "sharp";
import { EsquemaCenas, EsquemaLote, EsquemaRevisao, type CartaGerada, type Cena } from "@/ia/esquemas";
import {
  montarPromptImagem, promptCenas, promptLote, promptRevisao, SISTEMA_CENA, SISTEMA_ESCRITOR, SISTEMA_REVISOR, type CartaExistente,
} from "@/ia/prompts";
import { assinatura, chave, filtrarIneditas } from "@/ia/unicidade";
import { config } from "./config";
import { clienteServico } from "./supabase";

type Banco = ReturnType<typeof clienteServico>;

async function lerExistentes(banco: Banco): Promise<CartaExistente[]> {
  const todas: CartaExistente[] = [];
  for (let de = 0; ; de += 1000) {
    const { data, error } = await banco.from("cartas")
      .select("titulo, causa, virada, objetoChave:objeto_chave, resumoUnico:resumo_unico").order("numero").range(de, de + 999);
    if (error) throw error;
    todas.push(...(data as unknown as CartaExistente[]));
    if (data.length < 1000) return todas;
  }
}

/** Reserva o orçamento. Só libera se sobrar pelo menos 50% dele depois deste lote. */
export async function reservarGeracao(userId: string): Promise<{ id: string } | { motivo: string }> {
  const c = config();
  if (!c.temChaveIA) return { motivo: "sem_chave" };
  const { data, error } = await clienteServico().rpc("fa_reservar_geracao", {
    p_user: userId,
    p_estimativa: c.estimativaTexto + c.cartasPorLote * c.tokensPorImagem,
    p_orcamento: c.orcamentoTokensMes,
    p_lotes_por_dia: c.lotesPorJogadorPorDia,
  });
  if (error) { console.error("reservar geração", error); return { motivo: "erro" }; }
  return data.liberada ? { id: data.id as string } : { motivo: data.motivo as string };
}

export async function gerarLote(geracaoId: string) {
  const c = config();
  const banco = clienteServico();
  let tokens = 0, criadas = 0, erro: string | null = null;
  const somar = (u: { totalTokens?: number }) => { tokens += u.totalTokens ?? 0; };
  const limite = AbortSignal.timeout(270_000);

  try {
    const existentes = await lerExistentes(banco);

    // 1. Escreve com folga de 2, porque algumas podem ser recusadas.
    const lote = await generateText({
      model: gateway(c.modeloEscritor), system: SISTEMA_ESCRITOR, prompt: promptLote(c.cartasPorLote + 2, existentes),
      output: Output.object({ schema: EsquemaLote }), maxOutputTokens: 16_000, abortSignal: limite, maxRetries: 1,
    });
    somar(lote.usage);
    const candidatas = filtrarIneditas(lote.output.cartas, existentes);

    // 2. Um segundo modelo confere repetição, lógica e limites.
    let aprovadas: CartaGerada[] = [];
    if (candidatas.length) {
      const revisao = await generateText({
        model: gateway(c.modeloRevisor), system: SISTEMA_REVISOR, prompt: promptRevisao(candidatas, existentes),
        output: Output.object({ schema: EsquemaRevisao }), maxOutputTokens: 8_000, abortSignal: limite, maxRetries: 1,
      });
      somar(revisao.usage);
      const notas = new Map(revisao.output.avaliacoes.map((a) => [a.indice, a]));
      aprovadas = candidatas.filter((_, i) => {
        const n = notas.get(i);
        return n && !n.repetida && n.logicaFecha && !n.frenteEntregaResposta && n.respeitaLimites;
      }).slice(0, c.cartasPorLote);
    }
    if (!aprovadas.length) throw new Error("nenhuma carta passou na revisão");

    // 3. Descreve a cena em dados. O estilo é fixo e entra no código.
    const cenas = await generateText({
      model: gateway(c.modeloRevisor), system: SISTEMA_CENA, prompt: promptCenas(aprovadas),
      output: Output.object({ schema: EsquemaCenas }), maxOutputTokens: 8_000, abortSignal: limite, maxRetries: 1,
    });
    somar(cenas.usage);
    if (cenas.output.cenas.length !== aprovadas.length) throw new Error("número de cenas diferente do número de cartas");

    // 4. Pinta e salva cada carta. Se uma falhar, as outras continuam.
    const resultados = await Promise.allSettled(aprovadas.map(async (carta, i) => {
      const caminho = await pintar(banco, cenas.output.cenas[i], limite, () => { tokens += c.tokensPorImagem; });
      return salvar(banco, carta, cenas.output.cenas[i], caminho);
    }));
    criadas = resultados.filter((r) => r.status === "fulfilled" && r.value).length;
    const falhas = resultados.filter((r) => r.status === "rejected");
    falhas.forEach((f) => console.error("carta não criada", f.reason));
    if (!criadas) throw new Error("nenhuma carta foi salva");
  } catch (e) {
    erro = e instanceof Error ? e.message.slice(0, 500) : "erro desconhecido";
    console.error("geração falhou", e);
  }

  const { data: g } = await banco.from("geracoes").select("tokens_reservados").eq("id", geracaoId).single();
  await banco.from("geracoes").update({
    situacao: erro ? "falhou" : "pronta", erro, cartas_criadas: criadas, terminada_em: new Date().toISOString(),
    // Uma chamada interrompida pode ter sido cobrada sem informar o uso: na falha, conta a reserva inteira.
    tokens_usados: erro ? Math.max(tokens, g?.tokens_reservados ?? 0) : tokens,
  }).eq("id", geracaoId);
}

async function pintar(banco: Banco, cena: Cena, abortSignal: AbortSignal, aoCobrar: () => void) {
  const { image } = await generateImage({
    model: gateway.image(config().modeloImagem), prompt: montarPromptImagem(cena), size: "1152x1872", abortSignal, maxRetries: 1,
  });
  aoCobrar();
  const webp = await sharp(image.uint8Array).resize(816, 1326, { fit: "cover" }).webp({ quality: 84 }).toBuffer();
  const nome = `${crypto.randomUUID()}.webp`;
  const { error } = await banco.storage.from("cartas").upload(nome, webp, { contentType: "image/webp", cacheControl: "31536000" });
  if (error) throw error;
  return nome;
}

/** O banco tem a palavra final: título e assinatura são únicos. */
async function salvar(banco: Banco, carta: CartaGerada, cena: Cena, arquivo: string) {
  const { error } = await banco.from("cartas").insert({
    titulo: carta.titulo, titulo_chave: chave(carta.titulo), tipo: carta.tipo, dificuldade: carta.dificuldade,
    frente: carta.frente, resposta: carta.resposta, como_foi: carta.comoFoi, fatos: carta.fatos, dicas: carta.dicas,
    imagem: banco.storage.from("cartas").getPublicUrl(arquivo).data.publicUrl, imagem_alt: cena.altPtBr,
    causa: carta.causa, virada: carta.virada, objeto_chave: carta.objetoChave, resumo_unico: carta.resumoUnico,
    assinatura: assinatura(carta), cena,
  });
  if (!error) return true;
  await banco.storage.from("cartas").remove([arquivo]);
  if (error.code === "23505") return false;
  throw error;
}

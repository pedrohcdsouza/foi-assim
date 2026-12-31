import { redirect } from "next/navigation";
import beta from "@/dados/cartas-beta.json";
import { Jogo } from "@/jogo/Jogo";
import type { Carta } from "@/jogo/tipos";
import { modo } from "@/servidor/config";
import { jogadorAtual } from "@/servidor/supabase";

export const dynamic = "force-dynamic";

export default async function Jogar() {
  if (modo() === "release") {
    if (!(await jogadorAtual())) redirect("/entrar");
    return <Jogo />;
  }
  const cartas = beta.map(({ titulo, tipo, dificuldade, frente, resposta, comoFoi, fatos, dicas, imagem, imagemAlt }, i) =>
    ({ id: `beta-${i + 1}`, numero: i + 1, titulo, tipo, dificuldade, frente, resposta, comoFoi, fatos, dicas, imagem, imagemAlt }) as Carta);
  return <Jogo cartasBeta={cartas} />;
}

import Link from "next/link";
import { redirect } from "next/navigation";
import { Enfeite, Moldura } from "@/jogo/icones";
import { modo } from "@/servidor/config";
import { jogadorAtual } from "@/servidor/supabase";
import { Formulario } from "./Formulario";

export const dynamic = "force-dynamic";
export default async function Entrar() {
  if (modo() !== "release" || (await jogadorAtual())) redirect("/jogar");
  return <main className="tela aviso"><Moldura /><h1>Quem está jogando?</h1><Enfeite /><p>Com uma conta, você nunca recebe a mesma carta duas vezes.</p><Formulario /><Link href="/">Voltar ao início</Link></main>;
}

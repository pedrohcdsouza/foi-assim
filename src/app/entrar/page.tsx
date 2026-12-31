import Link from "next/link";
import { redirect } from "next/navigation";
import { Enfeite, Google, Moldura } from "@/jogo/icones";
import { modo } from "@/servidor/config";
import { jogadorAtual } from "@/servidor/supabase";

export const dynamic = "force-dynamic";
export default async function Entrar({ searchParams }: { searchParams: Promise<{ erro?: string }> }) {
  if (modo() !== "release" || (await jogadorAtual())) redirect("/jogar");
  const { erro } = await searchParams;
  return (
    <main className="tela aviso"><Moldura />
      <h1>Quem está jogando?</h1><Enfeite />
      <p>Com uma conta, você nunca recebe a mesma carta duas vezes.</p>
      {erro && <p className="erro" role="status">O login não foi concluído. Tente de novo.</p>}
      {/* Link comum: o login não pode ser carregado antes do toque. */}
      <a className="google" href="/auth/google"><Google />Entrar com Google</a>
      <small>Ao entrar, você confirma que tem 18 anos ou mais e aceita os <Link href="/termos">Termos</Link> e a <Link href="/privacidade">Privacidade</Link>.</small>
      <Link href="/">Voltar ao início</Link>
    </main>
  );
}

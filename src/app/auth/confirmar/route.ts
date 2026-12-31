import { NextResponse } from "next/server";
import { modo } from "@/servidor/config";
import { clienteSessao } from "@/servidor/supabase";

/** Destino dos links de e-mail. O parâmetro "para" só aceita páginas conhecidas. */
export async function GET(req: Request) {
  const url = new URL(req.url);
  const para = url.searchParams.get("para") === "nova-senha" ? "/nova-senha" : "/jogar";
  const codigo = url.searchParams.get("code");
  if (modo() === "release" && codigo) {
    const { error } = await (await clienteSessao()).auth.exchangeCodeForSession(codigo);
    if (!error) return NextResponse.redirect(new URL(para, url));
  }
  return NextResponse.redirect(new URL("/entrar", url));
}

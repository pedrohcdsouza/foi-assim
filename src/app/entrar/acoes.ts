"use server";
import { redirect } from "next/navigation";
import { z } from "zod";
import { modo } from "@/servidor/config";
import { clienteSessao, jogadorAtual } from "@/servidor/supabase";

export type Resultado = { erro?: string; aviso?: string } | null;
const Email = z.email("Digite um e-mail válido.").max(200);
const Senha = z.string().min(8, "A senha precisa ter pelo menos 8 caracteres.").max(72, "A senha pode ter no máximo 72 caracteres.");
const volta = (para: string) => `${(process.env.SITE_URL || "https://foiassim.pedrohcdsouza.com.br").replace(/\/$/, "")}/auth/confirmar?para=${para}`;
const primeiro = (e: z.ZodError) => ({ erro: e.issues[0].message });
const DEMAIS = "Muitas tentativas. Espere alguns minutos e tente de novo.";

export async function entrar(_: Resultado, f: FormData): Promise<Resultado> {
  if (modo() !== "release") redirect("/jogar");
  const email = Email.safeParse(f.get("email"));
  if (!email.success) return primeiro(email.error);
  const acao = f.get("acao");
  const auth = (await clienteSessao()).auth;

  if (acao === "recuperar") {
    const { error } = await auth.resetPasswordForEmail(email.data, { redirectTo: volta("nova-senha") });
    if (error?.status === 429) return { erro: DEMAIS };
    return { aviso: "Se houver uma conta com esse e-mail, o link para criar uma senha nova chega em instantes." };
  }

  const senha = Senha.safeParse(f.get("senha"));
  if (!senha.success) return primeiro(senha.error);
  if (acao === "criar") {
    if (f.get("maior") !== "on") return { erro: "Para criar a conta, confirme que você tem 18 anos ou mais." };
    const { data, error } = await auth.signUp({ email: email.data, password: senha.data, options: { emailRedirectTo: volta("jogar") } });
    if (error) return { erro: error.status === 429 ? DEMAIS : error.code === "weak_password" ? "Escolha uma senha mais forte." : "Não foi possível criar a conta. Se você já tem uma, use Entrar." };
    if (!data.session) return { aviso: "Falta só confirmar: abra o link que enviamos para o seu e-mail." };
  } else {
    const { error } = await auth.signInWithPassword({ email: email.data, password: senha.data });
    if (error) return { erro: error.status === 429 ? DEMAIS : error.code === "email_not_confirmed" ? "Confirme sua conta pelo link enviado ao seu e-mail." : "E-mail ou senha incorretos." };
  }
  redirect("/jogar");
}

export async function trocarSenha(_: Resultado, f: FormData): Promise<Resultado> {
  if (modo() !== "release") redirect("/jogar");
  const senha = Senha.safeParse(f.get("senha"));
  if (!senha.success) return primeiro(senha.error);
  if (!(await jogadorAtual())) return { erro: "O link expirou. Peça outro na tela de entrada." };
  const { error } = await (await clienteSessao()).auth.updateUser({ password: senha.data });
  if (error) return { erro: "Não foi possível trocar a senha. Escolha uma diferente da anterior." };
  redirect("/jogar");
}

export async function sair() {
  if (modo() === "release") await (await clienteSessao()).auth.signOut();
  redirect("/");
}

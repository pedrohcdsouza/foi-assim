"use client";
import { useActionState } from "react";
import { Enfeite, Moldura } from "@/jogo/icones";
import { trocarSenha } from "../entrar/acoes";

export default function NovaSenha() {
  const [resultado, enviar, enviando] = useActionState(trocarSenha, null);
  return <main className="tela aviso"><Moldura /><h1>Nova senha</h1><Enfeite />
    <form action={enviar} className="formulario">
      <label>Senha nova<input name="senha" type="password" required minLength={8} maxLength={72} autoComplete="new-password" /></label>
      <p role="status" className="erro">{resultado?.erro}</p>
      <button className="ouro" disabled={enviando}>Salvar senha</button>
    </form></main>;
}

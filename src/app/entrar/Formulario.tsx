"use client";
import { useActionState, useState } from "react";
import { entrar } from "./acoes";

export function Formulario() {
  const [resultado, enviar, enviando] = useActionState(entrar, null);
  const [acao, setAcao] = useState<"entrar" | "criar" | "recuperar">("entrar");
  const [email, setEmail] = useState("");
  const rotulo = { entrar: "Entrar", criar: "Criar conta", recuperar: "Enviar link" }[acao];
  return (
    <form action={enviar} className="formulario">
      <input type="hidden" name="acao" value={acao} />
      <label>E-mail<input name="email" type="email" autoComplete="email" required maxLength={200} value={email} onChange={(e) => setEmail(e.target.value)} /></label>
      {acao !== "recuperar" && <label>Senha<input name="senha" type="password" required minLength={8} maxLength={72} autoComplete={acao === "criar" ? "new-password" : "current-password"} /></label>}
      {acao === "criar" && <label className="marcar"><input name="maior" type="checkbox" required />Tenho 18 anos ou mais</label>}
      <p role="status" className={resultado?.erro ? "erro" : ""}>{resultado?.erro ?? resultado?.aviso}</p>
      <button className="ouro" disabled={enviando}>{enviando ? "Um instante" : rotulo}</button>
      <div className="trocas">
        <button type="button" className="texto" onClick={() => setAcao(acao === "criar" ? "entrar" : "criar")}>{acao === "criar" ? "Já tenho conta" : "Criar conta"}</button>
        <button type="button" className="texto" onClick={() => setAcao(acao === "recuperar" ? "entrar" : "recuperar")}>{acao === "recuperar" ? "Voltar" : "Esqueci a senha"}</button>
      </div>
    </form>
  );
}

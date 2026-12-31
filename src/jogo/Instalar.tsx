"use client";
import { useEffect, useRef, useState } from "react";

type Convite = Event & { prompt: () => Promise<unknown> };

/** Explica como jogar sem internet e como pôr o ícone na tela inicial. */
export function Instalar() {
  const caixa = useRef<HTMLDialogElement>(null);
  const [convite, setConvite] = useState<Convite | null>(null);
  const [aparelho, setAparelho] = useState<"apple" | "outro" | "instalado">("outro");
  useEffect(() => {
    if (matchMedia("(display-mode: standalone)").matches) setAparelho("instalado");
    else if (/iPhone|iPad|iPod/.test(navigator.userAgent) || (navigator.platform === "MacIntel" && navigator.maxTouchPoints > 1)) setAparelho("apple");
    const guardar = (e: Event) => { e.preventDefault(); setConvite(e as Convite); };
    const pronto = () => { setConvite(null); setAparelho("instalado"); };
    addEventListener("beforeinstallprompt", guardar); addEventListener("appinstalled", pronto);
    return () => { removeEventListener("beforeinstallprompt", guardar); removeEventListener("appinstalled", pronto); };
  }, []);
  const instalar = async () => { await convite?.prompt(); setConvite(null); };
  return <>
    <button type="button" className="texto" onClick={() => caixa.current?.showModal()}>Jogar sem internet</button>
    <dialog ref={caixa} aria-labelledby="offline">
      <h2 id="offline">Jogar sem internet</h2>
      <ol>
        <li>Entre na sua conta com internet e espere aparecer “Pronto para jogar sem internet”.</li>
        <li>Depois, abra o jogo por este mesmo endereço, mesmo sem conexão.</li>
        <li>Quando a internet voltar, abra o jogo de novo. O que você jogou vai para a sua conta.</li>
        {aparelho === "apple" && <li>Para guardar por mais tempo, toque em Compartilhar no Safari e em Adicionar à Tela de Início. Abra pelo ícone uma vez com internet e entre na conta por lá também.</li>}
        {aparelho === "outro" && !convite && <li>Para ter o ícone na tela inicial, abra o menu do navegador e toque em Instalar ou Adicionar à tela inicial.</li>}
      </ol>
      {convite && <button type="button" className="ouro" onClick={() => void instalar()}>Instalar no celular</button>}
      <button type="button" className={convite ? "texto" : "ouro"} onClick={() => caixa.current?.close()}>Entendi</button>
    </dialog>
  </>;
}

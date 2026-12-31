"use client";
import { useRef } from "react";

export function ComoSeJoga() {
  const caixa = useRef<HTMLDialogElement>(null);
  return <>
    <button type="button" className="texto" onClick={() => caixa.current?.showModal()}>Como se joga</button>
    <dialog ref={caixa} aria-labelledby="regras">
      <h2 id="regras">Como se joga</h2>
      <ol>
        <li>Quem está com o celular lê a frente da carta em voz alta e mostra a imagem.</li>
        <li>Depois, vira a tela para si e toca no selo de cera para ler o verso. Outro toque esconde.</li>
        <li>Os outros tentam descobrir o que aconteceu. Só valem perguntas de sim ou não.</li>
        <li>No verso, acenda uma vela a cada fato descoberto. Se todos travarem, leia uma dica. Com as três velas acesas, o caso está encerrado.</li>
      </ol>
      <button type="button" className="ouro" onClick={() => caixa.current?.close()}>Entendi</button>
    </dialog>
  </>;
}

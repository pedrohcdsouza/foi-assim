import Link from "next/link";
import { ComoSeJoga } from "@/jogo/ComoSeJoga";
import { Enfeite } from "@/jogo/icones";
import { modo } from "@/servidor/config";
import { jogadorAtual } from "@/servidor/supabase";
import { sair } from "./entrar/acoes";

export const dynamic = "force-dynamic";

export default async function Inicio() {
  const release = modo() === "release";
  const jogador = release ? await jogadorAtual() : null;
  return (
    <main className="tela inicio">
      {/* eslint-disable-next-line @next/next/no-img-element */}
      <img className="cena" src="/inicio.webp" alt="Cartas de dorso dourado entre velas e lírios, com um baralho, algemas, um relógio de bolso e uma taça tombada" fetchPriority="high" />
      <div className="titulo"><h1>Foi<br />assim?</h1><Enfeite /><p>Uma morte estranha. Só um de vocês sabe a verdade.</p></div>
      <div className="acoes">
        <Link className="ouro" href={release && !jogador ? "/entrar" : "/jogar"}>{release && !jogador ? "Entrar para jogar" : "Tirar uma carta"}</Link>
        <ComoSeJoga />
        {jogador && <form action={sair}><button className="texto">Sair da conta</button></form>}
        <small>{release ? "" : "Versão beta. "}Para maiores de 18 anos. Contém violência.</small>
      </div>
    </main>
  );
}

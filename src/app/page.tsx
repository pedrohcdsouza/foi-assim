import Link from "next/link";
import { ComoSeJoga } from "@/jogo/ComoSeJoga";
import { Brasas } from "@/jogo/Brasas";
import { Conta } from "@/jogo/Conta";
import { Enfeite } from "@/jogo/icones";
import { Instalar } from "@/jogo/Instalar";
import { modo } from "@/servidor/config";
import { jogadorAtual, progresso } from "@/servidor/supabase";
import { sair } from "./entrar/acoes";

export const dynamic = "force-dynamic";

export default async function Inicio() {
  const release = modo() === "release";
  const jogador = release ? await jogadorAtual() : null;
  const placar = jogador ? await progresso(jogador.id) : null;
  const acabou = placar !== null && placar.jogadas >= placar.total;
  return (
    <main className="tela inicio">
      {/* eslint-disable-next-line @next/next/no-img-element */}
      <img className="cena" src="/inicio.webp" alt="Cartas de dorso dourado entre velas e lírios, com um baralho, algemas, um relógio de bolso e uma taça tombada" fetchPriority="high" />
      <Brasas quantas={16} />
      <div className="titulo"><h1>Foi<br />assim?</h1><Enfeite /><p>Uma morte estranha. Só um de vocês sabe a verdade.</p></div>
      <div className="acoes">
        {jogador && (
          <Conta id={jogador.id} nome={jogador.nome} placar={placar} sair={sair} />
        )}
        <Link className="ouro" href={release && !jogador ? "/entrar" : "/jogar"}>{release && !jogador ? "Entrar para jogar" : acabou ? "Ver se há cartas novas" : "Tirar uma carta"}</Link>
        <div className="ajuda"><ComoSeJoga />{release && <Instalar />}</div>
        <small>{release ? "" : "Versão beta. "}Para maiores de 18 anos. Contém violência.</small>
        <nav className="rodape"><Link href="/privacidade">Privacidade</Link><Link href="/termos">Termos</Link></nav>
      </div>
    </main>
  );
}

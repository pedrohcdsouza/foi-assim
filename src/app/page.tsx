import Link from "next/link";
import { ComoSeJoga } from "@/jogo/ComoSeJoga";
import { Brasas } from "@/jogo/Brasas";
import { Enfeite, inicial } from "@/jogo/icones";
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
          <section className="conta" aria-label="Sua conta">
            <span className="inicial" aria-hidden="true">{inicial(jogador.nome)}</span>
            <div><strong>{jogador.nome}</strong>{placar && <span>{placar.jogadas} de {placar.total} cartas jogadas</span>}</div>
            <form action={sair}><button>Sair</button></form>
            {placar && <progress max={Math.max(1, placar.total)} value={placar.jogadas} aria-hidden="true" />}
          </section>
        )}
        <Link className="ouro" href={release && !jogador ? "/entrar" : "/jogar"}>{release && !jogador ? "Entrar para jogar" : acabou ? "Ver se há cartas novas" : "Tirar uma carta"}</Link>
        <ComoSeJoga />
        <small>{release ? "" : "Versão beta. "}Para maiores de 18 anos. Contém violência.</small>
        <nav className="rodape"><Link href="/privacidade">Privacidade</Link><Link href="/termos">Termos</Link></nav>
      </div>
    </main>
  );
}

"use client";
import Link from "next/link";
import { useCallback, useEffect, useState } from "react";
import { concluirCarta, lerBaralho, MUDOU, placar, sincronizar, type Baralho } from "./baralho";
import { Brasas } from "./Brasas";
import { AltoFalante, Enfeite, inicial, Moldura, Selo, Vela } from "./icones";
import { prepararOffline } from "./offline";
import { guardarSom, somLigado, tocar, type Som } from "./sons";
import type { Carta } from "./tipos";

const TIPO = { assassinato: "Assassinato", acidente: "Acidente", azar: "Azar", desastre: "Desastre" };
const DIFICULDADE = { facil: "fácil", medio: "médio", dificil: "difícil" };
const GUARDADO = "foi-assim:beta";
const APAGADAS = [false, false, false];
const FAGULHAS = Array.from({ length: 22 }, (_, i) => {
  const angulo = (i / 22) * Math.PI * 2, longe = 130 + ((i * 47) % 90);
  return { "--x": `${Math.round(Math.cos(angulo) * longe)}px`, "--y": `${Math.round(Math.sin(angulo) * longe)}px` } as React.CSSProperties;
});

/** Beta: as cartas vêm prontas e giram em ciclo. Release: as inéditas ficam guardadas no celular e o servidor confere o progresso. */
export function Jogo({ cartasBeta, jogador }: { cartasBeta?: Carta[]; jogador?: { id: string; nome: string } }) {
  return jogador ? <JogoConta {...jogador} /> : <JogoBeta cartas={cartasBeta ?? []} />;
}

function JogoBeta({ cartas }: { cartas: Carta[] }) {
  const [ordem, setOrdem] = useState<string[] | null>(null);
  const abrir = (lista: string[]) => {
    try { localStorage.setItem(GUARDADO, JSON.stringify(lista)); } catch {}
    setOrdem(lista);
  };
  useEffect(() => {
    const ids = cartas.map((c) => c.id);
    let salva: unknown;
    try { salva = JSON.parse(localStorage.getItem(GUARDADO) ?? "null"); } catch {}
    const valida = Array.isArray(salva) && salva.length === ids.length && ids.every((id) => (salva as string[]).includes(id));
    abrir(valida ? (salva as string[]) : ids);
  }, [cartas]);
  if (!ordem) return <Aviso titulo="Abrindo o baralho" texto="" />;
  return <Mesa key={ordem[0]} carta={cartas.find((c) => c.id === ordem[0])!} proxima={() => abrir([...ordem.slice(1), ordem[0]])} concluir={() => {}} />;
}

/** Com internet lenta, o jogo abre com o que está guardado e sincroniza por trás. */
const ESPERA_REDE = 3000;

function JogoConta({ id, nome }: { id: string; nome: string }) {
  const [carta, setCarta] = useState<Carta | null>(null);
  const [baralho, setBaralho] = useState<Baralho | null>(null);
  const [ocupado, setOcupado] = useState(true);
  const [falha, setFalha] = useState<string | null>(null);

  const pedir = useCallback(async (espera?: number) => {
    setOcupado(true); setFalha(null);
    const pedido = sincronizar(id);
    void pedido.then((r) => { if (r.ok) prepararOffline(r.baralho.cartas); });
    const r = await (espera ? Promise.race([pedido, new Promise<null>((ok) => setTimeout(() => ok(null), espera))]) : pedido);
    const b = r?.ok ? r.baralho : lerBaralho(id);
    if (r && !r.ok && r.motivo === "login" && !b?.cartas.length) { location.href = "/entrar"; return; }
    if (b?.cartas.length || r?.ok) { setBaralho(b); setCarta((atual) => atual ?? b!.cartas[0] ?? null); }
    else if (r && !r.ok) { setBaralho(b); setFalha(r.mensagem); }
    // Sem nada guardado, continua esperando a rede.
    else { const fim = await pedido; if (fim.ok) { setBaralho(fim.baralho); setCarta(fim.baralho.cartas[0] ?? null); } else setFalha(fim.mensagem); }
    setOcupado(false);
  }, [id]);

  useEffect(() => { void pedir(ESPERA_REDE); }, [pedir]);

  // O placar acompanha o que está guardado. A carta aberta não muda no meio da partida.
  useEffect(() => {
    const mudou = () => setBaralho(lerBaralho(id));
    const voltou = () => { if (!document.hidden && navigator.onLine && lerBaralho(id)?.pendentes.length) void sincronizar(id); };
    addEventListener(MUDOU, mudou); addEventListener("online", voltou); document.addEventListener("visibilitychange", voltou);
    return () => { removeEventListener(MUDOU, mudou); removeEventListener("online", voltou); document.removeEventListener("visibilitychange", voltou); };
  }, [id]);

  // Enquanto cartas novas são escritas, confere sozinho de tempos em tempos.
  const esperando = !carta && !falha && baralho?.aviso === "gerando";
  useEffect(() => {
    if (!esperando) return;
    const t = setInterval(() => void pedir(), 15_000);
    return () => clearInterval(t);
  }, [esperando, pedir]);

  // Com a terceira vela acesa, a carta já conta como jogada, mesmo que a pessoa feche o jogo em seguida.
  const concluir = useCallback((qual: string) => concluirCarta(id, qual), [id]);
  const proxima = () => {
    const seguinte = lerBaralho(id)?.cartas.find((c) => c.id !== carta?.id) ?? null;
    setCarta(seguinte);
    if (!seguinte) void pedir();
  };

  if (carta) return <Mesa key={carta.id} carta={carta} proxima={proxima} concluir={concluir} nome={nome} placar={baralho ? placar(baralho) : undefined} />;
  if (falha) return baralho
    ? <Aviso titulo="Sem cartas guardadas" texto="Você jogou todas as que estavam neste celular. Conecte à internet para enviar seu progresso e ver se há novas.">
        <button className="ouro" disabled={ocupado} onClick={() => void pedir()}>Tentar de novo</button></Aviso>
    : <Aviso titulo="A carta não abriu" texto={falha}><button className="ouro" disabled={ocupado} onClick={() => void pedir()}>Tentar de novo</button></Aviso>;
  if (!baralho || (ocupado && !esperando)) return <Aviso titulo="Abrindo o baralho" texto="" />;
  return esperando
    ? <Aviso titulo="Você jogou todas" texto="Estamos escrevendo cartas novas. Leva alguns minutos, e esta tela atualiza sozinha." />
    : <Aviso titulo="As cartas acabaram" texto="Você já jogou todas as que existem. Volte outro dia para ver se chegaram novas.">
        <button className="ouro" disabled={ocupado} onClick={() => void pedir()}>Verificar agora</button></Aviso>;
}

function Aviso({ titulo, texto, children }: { titulo: string; texto: string; children?: React.ReactNode }) {
  return <main className="tela aviso"><Moldura /><h1>{titulo}</h1><Enfeite /><p role="status">{texto}</p>{children}<Link href="/">Voltar ao início</Link></main>;
}

function Mesa({ carta, proxima, concluir, nome, placar }: {
  carta: Carta; proxima: () => void; concluir: (id: string) => void;
  nome?: string; placar?: { jogadas: number; total: number };
}) {
  const [aberta, setAberta] = useState(false);
  const [acesas, setAcesas] = useState(APAGADAS);
  const [dicas, setDicas] = useState(0);
  const [som, setSom] = useState(somLigado);
  const efeito = (qual: Som, atraso?: number) => { if (som) tocar(qual, atraso); };

  useEffect(() => { if (somLigado()) tocar("carta"); }, []);

  // O verso nunca fica aberto se o celular bloquear ou a pessoa trocar de aplicativo.
  useEffect(() => {
    const esconder = () => { if (document.hidden) setAberta(false); };
    document.addEventListener("visibilitychange", esconder);
    return () => document.removeEventListener("visibilitychange", esconder);
  }, []);

  const total = acesas.filter(Boolean).length;
  const venceu = total === acesas.length;
  useEffect(() => { if (venceu) concluir(carta.id); }, [venceu, concluir, carta.id]);
  const acender = (i: number) => {
    const novas = acesas.map((v, j) => (j === i ? !v : v));
    const quantas = novas.filter(Boolean).length;
    setAcesas(novas);
    if (!novas[i]) efeito("apagar");
    else { efeito(`vela${quantas}` as Som); if (quantas === novas.length) efeito("encerrado", 0.35); }
  };
  const virar = () => { setAberta(!aberta); efeito("virar"); };
  const verDica = () => { setDicas(dicas === carta.dicas.length ? 1 : dicas + 1); efeito("dica"); };
  const trocarSom = () => { setSom(!som); guardarSom(!som); if (!som) tocar("ligar"); };

  return (
    <main className={`tela mesa${aberta ? " aberta" : ""}`}>
      <div className="carta">
        <article className="face frente" aria-hidden={aberta} inert={aberta}>
          {/* eslint-disable-next-line @next/next/no-img-element */}
          <img className="cena" src={carta.imagem} alt={carta.imagemAlt} draggable={false} />
          <Brasas />
          <header>
            <Link href="/" className="marca">Foi assim?</Link>
            <span className="lado-direito">
              <span>{TIPO[carta.tipo]}, {DIFICULDADE[carta.dificuldade]}{placar && <small>{placar.jogadas} de {placar.total} jogadas</small>}</span>
              {nome && <Link href="/" className="inicial" aria-label={`Conta de ${nome}. Voltar ao início`}>{inicial(nome)}</Link>}
            </span>
          </header>
          <div className="enunciado">
            <h1>{carta.titulo}</h1><Enfeite /><p>{carta.frente}</p>
            <div className="linha-velas" role="img" aria-label={`${total} de 3 fatos descobertos`}>{acesas.map((a, i) => <Vela key={i} acesa={a} />)}</div>
          </div>
        </article>

        <article className="face verso" aria-hidden={!aberta} inert={!aberta}>
          {/* eslint-disable-next-line @next/next/no-img-element */}
          <img className="faixa" src={carta.imagem} alt="" draggable={false} />
          <header><span className="marca">Foi assim.</span><span>{carta.titulo}</span></header>
          <div className="historia">
            <h2>{carta.resposta}</h2><p>{carta.comoFoi}</p>
            <h3>Acenda uma vela a cada descoberta</h3>
            <div>{carta.fatos.map((f, i) => <button key={f} type="button" className={`fato${acesas[i] ? " aceso" : ""}`} aria-pressed={acesas[i]} onClick={() => acender(i)}><Vela acesa={acesas[i]} /><span>{f}</span></button>)}</div>
            {venceu
              ? <button type="button" className="ouro" onClick={proxima}>Caso encerrado. Outra carta</button>
              : <button type="button" className="dica" onClick={verDica}>
                  {dicas ? <span key={dicas}><b>Dica {dicas} de {carta.dicas.length}</b>{carta.dicas[dicas - 1]}</span> : <b>Ver uma dica</b>}</button>}
          </div>
        </article>
      </div>

      <button type="button" className="selo" aria-pressed={aberta} onClick={virar}>
        <Selo /><span>{aberta ? "Esconder o verso" : "Ver o verso"}</span>
      </button>
      <button type="button" className="som" aria-pressed={som} aria-label="Som" onClick={trocarSom}><AltoFalante ligado={som} /></button>
      <div className="luz" aria-hidden="true" style={{ opacity: total / acesas.length }} />
      <Moldura />
      {venceu && <div className="encerramento" aria-hidden="true">
        <div className="carimbo"><Selo /><strong>Caso encerrado</strong></div>
        {FAGULHAS.map((f, i) => <i key={i} style={f} />)}
      </div>}
    </main>
  );
}

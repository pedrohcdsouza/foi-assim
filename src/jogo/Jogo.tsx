"use client";
import Link from "next/link";
import { useCallback, useEffect, useState } from "react";
import { Enfeite, Moldura, Selo, Vela } from "./icones";
import type { Carta, EstadoJogo } from "./tipos";

const TIPO = { assassinato: "Assassinato", acidente: "Acidente", azar: "Azar", desastre: "Desastre" };
const DIFICULDADE = { facil: "fácil", medio: "médio", dificil: "difícil" };
const GUARDADO = "foi-assim:beta";
const APAGADAS = [false, false, false];

/** Beta: as cartas vêm prontas e giram em ciclo. Release: o servidor decide a próxima. */
export function Jogo({ cartasBeta }: { cartasBeta?: Carta[] }) {
  const beta = Boolean(cartasBeta);
  const [estado, setEstado] = useState<EstadoJogo | null>(null);
  const [ordem, setOrdem] = useState<string[]>([]);
  const [ocupado, setOcupado] = useState(false);
  const [falha, setFalha] = useState<string | null>(null);

  const abrirBeta = useCallback((lista: string[]) => {
    try { localStorage.setItem(GUARDADO, JSON.stringify(lista)); } catch {}
    setOrdem(lista);
    setEstado({ carta: cartasBeta!.find((c) => c.id === lista[0])!, restantes: lista.length - 1, total: lista.length });
  }, [cartasBeta]);

  const pedir = useCallback(async (corpo?: object) => {
    setOcupado(true); setFalha(null);
    try {
      const r = await fetch("/api/carta", corpo
        ? { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(corpo) } : undefined);
      if (r.status === 401) { location.href = "/entrar"; return; }
      const dados = await r.json();
      if (!r.ok) throw new Error(dados.erro);
      setEstado(dados);
    } catch (e) {
      setFalha(e instanceof Error && e.message && !(e instanceof TypeError) ? e.message : "Sem conexão. Confira a internet e tente de novo.");
    } finally { setOcupado(false); }
  }, []);

  useEffect(() => {
    if (!cartasBeta) { void pedir(); return; }
    const ids = cartasBeta.map((c) => c.id);
    let salva: unknown;
    try { salva = JSON.parse(localStorage.getItem(GUARDADO) ?? "null"); } catch {}
    const valida = Array.isArray(salva) && salva.length === ids.length && ids.every((id) => (salva as string[]).includes(id));
    abrirBeta(valida ? (salva as string[]) : ids);
  }, [cartasBeta, pedir, abrirBeta]);

  // Enquanto cartas novas são escritas, confere sozinho de tempos em tempos.
  const esperando = estado?.aviso === "gerando";
  useEffect(() => {
    if (!esperando) return;
    const t = setInterval(() => void pedir(), 15_000);
    return () => clearInterval(t);
  }, [esperando, pedir]);

  const proxima = () => beta ? abrirBeta([...ordem.slice(1), ordem[0]]) : void pedir({ atual: estado?.carta?.id ?? null });

  if (!estado) return <Aviso titulo={falha ? "A carta não abriu" : "Abrindo o baralho"} texto={falha ?? ""}>
    {falha && <button className="ouro" onClick={() => void pedir()}>Tentar de novo</button>}</Aviso>;
  if (!estado.carta) return esperando
    ? <Aviso titulo="Você jogou todas" texto="Estamos escrevendo cartas novas. Leva alguns minutos, e esta tela atualiza sozinha." />
    : <Aviso titulo="As cartas acabaram" texto="Você já jogou todas as que existem. Volte outro dia para ver se chegaram novas.">
        <button className="ouro" disabled={ocupado} onClick={() => void pedir()}>Verificar agora</button></Aviso>;

  return <Mesa key={estado.carta.id} carta={estado.carta} ocupado={ocupado} falha={falha} proxima={proxima} />;
}

function Aviso({ titulo, texto, children }: { titulo: string; texto: string; children?: React.ReactNode }) {
  return <main className="tela aviso"><Moldura /><h1>{titulo}</h1><Enfeite /><p role="status">{texto}</p>{children}<Link href="/">Voltar ao início</Link></main>;
}

function Mesa({ carta, ocupado, falha, proxima }: { carta: Carta; ocupado: boolean; falha: string | null; proxima: () => void }) {
  const [aberta, setAberta] = useState(false);
  const [acesas, setAcesas] = useState(APAGADAS);
  const [dicas, setDicas] = useState(0);

  // O verso nunca fica aberto se o celular bloquear ou a pessoa trocar de aplicativo.
  useEffect(() => {
    const esconder = () => { if (document.hidden) setAberta(false); };
    document.addEventListener("visibilitychange", esconder);
    return () => document.removeEventListener("visibilitychange", esconder);
  }, []);

  const total = acesas.filter(Boolean).length;
  const venceu = total === acesas.length;
  const acender = (i: number) => setAcesas((a) => a.map((v, j) => (j === i ? !v : v)));

  return (
    <main className={`tela mesa${aberta ? " aberta" : ""}`}>
      <div className="carta">
        <article className="face frente" aria-hidden={aberta} inert={aberta}>
          {/* eslint-disable-next-line @next/next/no-img-element */}
          <img className="cena" src={carta.imagem} alt={carta.imagemAlt} draggable={false} />
          <header><Link href="/" className="marca">Foi assim?</Link><span>{TIPO[carta.tipo]}, {DIFICULDADE[carta.dificuldade]}</span></header>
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
              ? <button type="button" className="ouro" disabled={ocupado} onClick={proxima}>Caso encerrado. Outra carta</button>
              : <button type="button" className="dica" onClick={() => setDicas(dicas === carta.dicas.length ? 1 : dicas + 1)}>
                  {dicas ? <><b>Dica {dicas} de {carta.dicas.length}</b>{carta.dicas[dicas - 1]}</> : <b>Ver uma dica</b>}</button>}
            {falha && <p className="erro" role="status">{falha}</p>}
          </div>
        </article>
      </div>

      <button type="button" className="selo" aria-pressed={aberta} onClick={() => setAberta(!aberta)}>
        <Selo /><span>{aberta ? "Esconder o verso" : "Ver o verso"}</span>
      </button>
      <Moldura />
    </main>
  );
}

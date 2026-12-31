"use client";
import Link from "next/link";
import { useCallback, useEffect, useRef, useState } from "react";
import { Brasas } from "./Brasas";
import { AltoFalante, Enfeite, inicial, Moldura, Selo, Vela } from "./icones";
import { guardarSom, somLigado, tocar, type Som } from "./sons";
import { contar, type Carta, type EstadoJogo } from "./tipos";

const TIPO = { assassinato: "Assassinato", acidente: "Acidente", azar: "Azar", desastre: "Desastre" };
const DIFICULDADE = { facil: "fácil", medio: "médio", dificil: "difícil" };
const GUARDADO = "foi-assim:beta";
const APAGADAS = [false, false, false];
const FAGULHAS = Array.from({ length: 22 }, (_, i) => {
  const angulo = (i / 22) * Math.PI * 2, longe = 130 + ((i * 47) % 90);
  return { "--x": `${Math.round(Math.cos(angulo) * longe)}px`, "--y": `${Math.round(Math.sin(angulo) * longe)}px` } as React.CSSProperties;
});

/** Beta: as cartas vêm prontas e giram em ciclo. Release: o servidor decide a próxima. */
export function Jogo({ cartasBeta, nome }: { cartasBeta?: Carta[]; nome?: string }) {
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

  const buscar = useCallback(async (corpo?: object): Promise<EstadoJogo | null> => {
    const r = await fetch("/api/carta", corpo
      ? { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(corpo) } : undefined);
    if (r.status === 401) { location.href = "/entrar"; return null; }
    const dados = await r.json();
    if (!r.ok) throw new Error(dados.erro);
    return dados;
  }, []);

  const pedir = useCallback(async (corpo?: object) => {
    setOcupado(true); setFalha(null);
    try {
      const dados = await buscar(corpo);
      if (dados) setEstado(dados);
    } catch (e) {
      setFalha(e instanceof Error && e.message && !(e instanceof TypeError) ? e.message : "Sem conexão. Confira a internet e tente de novo.");
    } finally { setOcupado(false); }
  }, [buscar]);

  // Com a terceira vela acesa, a carta já conta como jogada, mesmo que a pessoa feche o jogo em seguida.
  const seguinte = useRef<{ de: string; estado: Promise<EstadoJogo | null> } | null>(null);
  const [concluida, setConcluida] = useState<string | null>(null);
  const concluir = useCallback((id: string) => {
    if (beta || seguinte.current?.de === id) return;
    const pedido = buscar({ atual: id }).catch(() => null);
    seguinte.current = { de: id, estado: pedido };
    void pedido.then((e) => { if (e) setConcluida(id); else if (seguinte.current?.de === id) seguinte.current = null; });
  }, [beta, buscar]);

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

  const proxima = async () => {
    if (beta) { abrirBeta([...ordem.slice(1), ordem[0]]); return; }
    const id = estado?.carta?.id ?? null;
    setOcupado(true);
    const pronta = seguinte.current?.de === id ? await seguinte.current?.estado : null;
    if (pronta) { setEstado(pronta); setOcupado(false); } else await pedir({ atual: id });
  };

  if (!estado) return <Aviso titulo={falha ? "A carta não abriu" : "Abrindo o baralho"} texto={falha ?? ""}>
    {falha && <button className="ouro" onClick={() => void pedir()}>Tentar de novo</button>}</Aviso>;
  if (!estado.carta) return esperando
    ? <Aviso titulo="Você jogou todas" texto="Estamos escrevendo cartas novas. Leva alguns minutos, e esta tela atualiza sozinha." />
    : <Aviso titulo="As cartas acabaram" texto="Você já jogou todas as que existem. Volte outro dia para ver se chegaram novas.">
        <button className="ouro" disabled={ocupado} onClick={() => void pedir()}>Verificar agora</button></Aviso>;

  return <Mesa key={estado.carta.id} carta={estado.carta} ocupado={ocupado} falha={falha} proxima={() => void proxima()}
    concluir={concluir} nome={nome} placar={beta ? undefined : { ...contar(estado), somar: concluida === estado.carta.id }} />;
}

function Aviso({ titulo, texto, children }: { titulo: string; texto: string; children?: React.ReactNode }) {
  return <main className="tela aviso"><Moldura /><h1>{titulo}</h1><Enfeite /><p role="status">{texto}</p>{children}<Link href="/">Voltar ao início</Link></main>;
}

function Mesa({ carta, ocupado, falha, proxima, concluir, nome, placar }: {
  carta: Carta; ocupado: boolean; falha: string | null; proxima: () => void; concluir: (id: string) => void;
  nome?: string; placar?: { jogadas: number; total: number; somar: boolean };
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
              <span>{TIPO[carta.tipo]}, {DIFICULDADE[carta.dificuldade]}{placar && <small>{placar.jogadas + (placar.somar ? 1 : 0)} de {placar.total} jogadas</small>}</span>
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
              ? <button type="button" className="ouro" disabled={ocupado} onClick={proxima}>Caso encerrado. Outra carta</button>
              : <button type="button" className="dica" onClick={verDica}>
                  {dicas ? <span key={dicas}><b>Dica {dicas} de {carta.dicas.length}</b>{carta.dicas[dicas - 1]}</span> : <b>Ver uma dica</b>}</button>}
            {falha && <p className="erro" role="status">{falha}</p>}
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

"use client";
import { useEffect, useState, useSyncExternalStore } from "react";
import { apagarBaralho, lerBaralho, MUDOU, placar as contarBaralho, sincronizar } from "./baralho";
import { inicial } from "./icones";
import { apagarOffline, lerPreparo, ouvirPreparo, prepararOffline } from "./offline";

type Placar = { jogadas: number; total: number };
const semServidor = { fase: "guardando", feitas: 0, de: 0 } as const;

/** Conta, progresso e situação das cartas guardadas. Abrir o início com internet já deixa tudo pronto. */
export function Conta({ id, nome, placar: doServidor, sair }: { id: string; nome: string; placar: Placar | null; sair: () => Promise<void> }) {
  const [placar, setPlacar] = useState(doServidor);
  const [rede, setRede] = useState(true);
  const [guardadas, setGuardadas] = useState(0);
  const [aviso, setAviso] = useState<string | null>(null);
  const preparo = useSyncExternalStore(ouvirPreparo, lerPreparo, () => semServidor);

  useEffect(() => {
    const mudou = () => { const b = lerBaralho(id); if (b) { setPlacar(contarBaralho(b)); setGuardadas(b.cartas.length); } };
    const conferir = async () => {
      if (document.hidden) return;
      const r = await sincronizar(id);
      setRede(r.ok || r.motivo !== "internet");
      if (r.ok) prepararOffline(r.baralho.cartas);
    };
    const caiu = () => setRede(false);
    mudou(); void conferir();
    addEventListener(MUDOU, mudou); addEventListener("online", conferir); addEventListener("offline", caiu); document.addEventListener("visibilitychange", conferir);
    return () => { removeEventListener(MUDOU, mudou); removeEventListener("online", conferir); removeEventListener("offline", caiu); document.removeEventListener("visibilitychange", conferir); };
  }, [id]);

  const cartas = (n: number) => `${n} ${n === 1 ? "carta guardada" : "cartas guardadas"}`;
  const situacao = aviso ?? (!rede ? `Sem internet, ${cartas(guardadas)}`
    : preparo.fase === "pronto" ? "Pronto para jogar sem internet"
    : preparo.fase === "guardando" ? (preparo.de ? `Guardando cartas: ${preparo.feitas} de ${preparo.de}` : "Guardando cartas")
    : preparo.fase === "falhou" ? "Não deu para guardar as cartas" : "Este navegador não joga sem internet");

  const encerrar = async () => {
    // Só sai depois de enviar o que foi jogado sem internet. Assim nada se perde.
    if (!(await sincronizar(id)).ok) { setAviso("Para sair, conecte à internet"); setTimeout(() => setAviso(null), 5000); return; }
    apagarBaralho(id); await apagarOffline(); await sair();
  };

  return (
    <section className="conta" aria-label="Sua conta">
      <span className="inicial" aria-hidden="true">{inicial(nome)}</span>
      <div><strong>{nome}</strong>{placar && <span>{placar.jogadas} de {placar.total} cartas jogadas</span>}</div>
      <form action={encerrar}><button>Sair</button></form>
      {placar && <progress max={Math.max(1, placar.total)} value={placar.jogadas} aria-hidden="true" />}
      <small role="status">{situacao}</small>
    </section>
  );
}

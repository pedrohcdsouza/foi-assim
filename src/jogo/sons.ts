/** Efeitos sonoros gerados na hora pelo navegador: nenhum arquivo para baixar e nenhuma música de terceiros. */
export type Som = "carta" | "virar" | "vela1" | "vela2" | "vela3" | "apagar" | "dica" | "encerrado" | "ligar";

const GUARDADO = "foi-assim:som";
const nota = (m: number) => 440 * 2 ** ((m - 69) / 12);

function ruido(ctx: BaseAudioContext, segundos: number) {
  const b = ctx.createBuffer(1, Math.ceil(ctx.sampleRate * segundos), ctx.sampleRate);
  const d = b.getChannelData(0);
  for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1;
  return b;
}

/** Saída com um pouco de sala e um limite para nada estourar. */
export function criarMesaDeSom(ctx: BaseAudioContext): AudioNode {
  const entrada = ctx.createGain(), limite = ctx.createDynamicsCompressor(), sala = ctx.createConvolver(), quanto = ctx.createGain();
  const eco = ctx.createBuffer(2, Math.ceil(ctx.sampleRate * 1.6), ctx.sampleRate);
  for (let c = 0; c < 2; c++) {
    const d = eco.getChannelData(c);
    for (let i = 0; i < d.length; i++) d[i] = (Math.random() * 2 - 1) * Math.exp((-4.2 * i) / ctx.sampleRate);
  }
  sala.buffer = eco; quanto.gain.value = 0.35;
  limite.threshold.value = -10; limite.ratio.value = 8;
  entrada.connect(limite); entrada.connect(sala).connect(quanto).connect(limite); limite.connect(ctx.destination);
  return entrada;
}

/** Agenda um efeito a partir de `t`. Funciona também em OfflineAudioContext, para medir o volume. */
export function agendar(ctx: BaseAudioContext, saida: AudioNode, som: Som, t: number) {
  const envelope = (inicio: number, sobe: number, dura: number, pico: number) => {
    const g = ctx.createGain();
    g.gain.setValueAtTime(0.0001, inicio);
    g.gain.exponentialRampToValueAtTime(pico, inicio + sobe);
    g.gain.exponentialRampToValueAtTime(0.0001, inicio + dura);
    g.connect(saida);
    return g;
  };
  const tom = (inicio: number, de: number, ate: number, dura: number, pico: number, sobe = 0.004) => {
    const o = ctx.createOscillator();
    o.frequency.setValueAtTime(de, inicio);
    if (ate !== de) o.frequency.exponentialRampToValueAtTime(ate, inicio + dura * 0.6);
    o.connect(envelope(inicio, sobe, dura, pico));
    o.start(inicio); o.stop(inicio + dura);
  };
  const sopro = (inicio: number, dura: number, de: number, ate: number, pico: number, sobe: number, q = 0.9) => {
    const s = ctx.createBufferSource(), f = ctx.createBiquadFilter();
    s.buffer = ruido(ctx, dura); f.type = "bandpass"; f.Q.value = q;
    f.frequency.setValueAtTime(de, inicio); f.frequency.exponentialRampToValueAtTime(ate, inicio + dura);
    s.connect(f).connect(envelope(inicio, sobe, dura, pico));
    s.start(inicio);
  };
  const caixinha = (inicio: number, m: number, pico: number, dura = 1.6) => {
    tom(inicio, nota(m), nota(m), dura, pico);
    tom(inicio, nota(m) * 3.01, nota(m) * 3.01, dura * 0.4, pico * 0.3);
    tom(inicio, nota(m) * 5.4, nota(m) * 5.4, dura * 0.18, pico * 0.16);
  };
  const batida = (inicio: number, pico: number, dura = 0.9) => tom(inicio, 170, 52, dura, pico, 0.003);
  const vela = (m: number) => {
    sopro(t, 0.14, 5200, 3000, 0.5, 0.006, 0.7);
    sopro(t + 0.09, 0.6, 500, 1700, 0.42, 0.08, 0.7);
    caixinha(t + 0.14, m, 0.26);
  };

  switch (som) {
    case "carta": sopro(t, 0.34, 900, 3800, 0.5, 0.2); batida(t + 0.3, 0.4, 0.22); sopro(t + 0.3, 0.06, 2600, 1400, 0.35, 0.003); break;
    case "virar": batida(t, 0.6, 0.18); sopro(t + 0.02, 0.36, 700, 3600, 1.3, 0.17); sopro(t + 0.33, 0.05, 3000, 1600, 0.9, 0.003); break;
    case "vela1": vela(69); break;
    case "vela2": vela(72); break;
    case "vela3": vela(76); break;
    case "apagar": sopro(t, 0.4, 1500, 320, 1.5, 0.05, 0.6); break;
    case "dica": caixinha(t, 76, 0.2, 1.1); caixinha(t + 0.16, 75, 0.2, 1.4); break;
    case "encerrado":
      sopro(t, 0.42, 400, 3000, 0.4, 0.38); batida(t + 0.42, 0.55, 1.2); sopro(t + 0.42, 0.12, 1800, 500, 0.6, 0.003, 0.5);
      [57, 64, 69, 73, 76, 81].forEach((m, i) => caixinha(t + 0.62 + i * 0.1, m, 0.13, 2.2));
      break;
    case "ligar": caixinha(t, 76, 0.22, 0.9); break;
  }
}

const VIBRA: Partial<Record<Som, number | number[]>> = { virar: 12, vela1: 18, vela2: 18, vela3: 18, encerrado: [18, 752, 60] };
let ctx: AudioContext | null = null;
let mesa: AudioNode | null = null;

export function somLigado() {
  try { return localStorage.getItem(GUARDADO) !== "desligado"; } catch { return true; }
}
export function guardarSom(ligado: boolean) {
  try { localStorage.setItem(GUARDADO, ligado ? "ligado" : "desligado"); } catch {}
}

/** O Safari pode calar o áudio quando a página sai da tela, mesmo dizendo que ele está ativo. */
const ehApple = () => /apple/i.test(navigator.vendor ?? "");
let refazer = false;
let relogio = { audio: -1, visto: 0 };

function montar() {
  const velho = ctx;
  // No iPhone: toca mesmo no modo silencioso. Quem não quer som usa o botão do jogo.
  const sessao = (navigator as Navigator & { audioSession?: { type: string } }).audioSession;
  if (sessao) sessao.type = "playback";
  ctx = new AudioContext(); mesa = criarMesaDeSom(ctx);
  refazer = false; relogio = { audio: -1, visto: 0 };
  void velho?.close().catch(() => {});
}

/** A cada toque na tela: cria o áudio, retoma ou monta de novo se ele travou. */
export function acordarSom() {
  if (typeof window === "undefined" || !window.AudioContext || !somLigado()) return;
  try {
    const agora = performance.now();
    const travou = !!ctx && ctx.state === "running" && relogio.audio === ctx.currentTime && agora - relogio.visto > 700;
    if (!ctx || refazer || travou || ctx.state === "closed") montar();
    const c = ctx!;
    if (c.state !== "running") {
      void c.resume().catch(() => {});
      setTimeout(() => { if (ctx === c && c.state !== "running") refazer = true; }, 400);
    }
    if (relogio.audio !== c.currentTime) relogio = { audio: c.currentTime, visto: agora };
  } catch {}
}

if (typeof document !== "undefined") {
  for (const tipo of ["touchend", "click", "keydown"]) document.addEventListener(tipo, acordarSom, true);
  document.addEventListener("visibilitychange", () => { if (ctx && !document.hidden && ehApple()) refazer = true; });
}

/** Nunca lança erro: sem áudio, o jogo segue igual. */
export function tocar(som: Som, atraso = 0) {
  if (typeof window === "undefined" || !window.AudioContext) return;
  // Antes do primeiro toque na tela o navegador bloqueia o áudio.
  if (navigator.userActivation && !navigator.userActivation.hasBeenActive) return;
  try {
    if (!ctx) montar();
    const c = ctx!, m = mesa!, pedido = performance.now();
    const ja = () => agendar(c, m, som, c.currentTime + 0.01 + atraso);
    if (c.state === "running") ja();
    // Se o áudio demorar a liberar, o efeito atrasado é descartado.
    else void c.resume().then(() => { if (performance.now() - pedido < 400) ja(); }).catch(() => {});
    const v = VIBRA[som];
    if (v !== undefined) navigator.vibrate?.(v);
  } catch {}
}

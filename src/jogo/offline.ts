import type { Carta } from "./tipos";

/** Guarda no celular as páginas, o código e as imagens. Quem entrega tudo sem internet é public/sw.js. */
const PAGINAS = "foi-assim-paginas", ARQUIVOS = "foi-assim-arquivos", IMAGENS = "foi-assim-imagens";
const FIXOS = ["/inicio.webp", "/damasco.svg", "/icone-192.png", "/manifest.webmanifest"];

export type Preparo = { fase: "guardando" | "pronto" | "falhou" | "indisponivel"; feitas: number; de: number };
let preparo: Preparo = { fase: "guardando", feitas: 0, de: 0 };
const ouvintes = new Set<() => void>();
const avisar = (p: Preparo) => { preparo = p; ouvintes.forEach((f) => f()); };
export const lerPreparo = () => preparo;
export const ouvirPreparo = (f: () => void) => { ouvintes.add(f); return () => { ouvintes.delete(f); }; };

async function guardarFaltantes(nome: string, enderecos: string[], aoGuardar?: () => void) {
  const cache = await caches.open(nome);
  const fila = [...new Set(enderecos)];
  await Promise.all(Array.from({ length: 4 }, async () => {
    for (let url = fila.shift(); url; url = fila.shift()) {
      if (!(await cache.match(url, { ignoreVary: true }))) await cache.add(url);
      aoGuardar?.();
    }
  }));
}
async function limparSobras(nome: string, manter: string[]) {
  const cache = await caches.open(nome);
  const certos = new Set(manter.map((u) => new URL(u, location.href).href));
  await Promise.all((await cache.keys()).filter((r) => !certos.has(r.url)).map((r) => cache.delete(r)));
}

/** Primeiro os arquivos, depois as páginas que dependem deles: a cópia guardada nunca fica pela metade. */
async function guardarPaginas() {
  const paginas = await Promise.all(["/", "/jogar"].map(async (url) => {
    const r = await fetch(url, { cache: "no-store" });
    if (!r.ok || r.redirected) throw new Error(`${url} não abriu`);
    return { url, r, html: await r.clone().text() };
  }));
  const daPagina = performance.getEntriesByType("resource").map((e) => e.name).filter((n) => n.startsWith(`${location.origin}/_next/static/`));
  const arquivos = [...new Set([...FIXOS, ...daPagina, ...paginas.flatMap(({ html }) => html.match(/\/_next\/static\/[^"'\\\s<>)]+\.(?:js|css|woff2)(?:\?[^"'\\\s<>)]*)?/g) ?? [])]
    .map((u) => new URL(u, location.href).href))];
  await guardarFaltantes(ARQUIVOS, arquivos);
  const cache = await caches.open(ARQUIVOS);
  const letras = (await Promise.all(arquivos.filter((u) => new URL(u).pathname.endsWith(".css")).map(async (css) => {
    const texto = await (await cache.match(css, { ignoreVary: true }))!.text();
    return [...texto.matchAll(/url\(["']?([^"')]+\.woff2[^"')]*)/g)].map((m) => new URL(m[1], css).href);
  }))).flat();
  await guardarFaltantes(ARQUIVOS, letras);
  const guarda = await caches.open(PAGINAS);
  await Promise.all(paginas.map(({ url, r }) => guarda.put(url, r)));
  await limparSobras(ARQUIVOS, [...arquivos, ...letras]);
}

let paginas: Promise<void> | null = null;
let fila: Promise<void> = Promise.resolve();

export function prepararOffline(cartas: Carta[]) {
  if (process.env.NODE_ENV !== "production") return;
  if (!("serviceWorker" in navigator) || !("caches" in window)) { avisar({ fase: "indisponivel", feitas: 0, de: 0 }); return; }
  fila = fila.then(async () => {
    const de = cartas.length; let feitas = 0;
    try {
      avisar({ fase: "guardando", feitas, de });
      paginas ??= navigator.serviceWorker.register("/sw.js").then(guardarPaginas);
      await paginas;
      const imagens = cartas.map((c) => c.imagem);
      await guardarFaltantes(IMAGENS, imagens, () => avisar({ fase: "guardando", feitas: ++feitas, de }));
      await limparSobras(IMAGENS, imagens);
      if (matchMedia("(display-mode: standalone)").matches) await navigator.storage?.persist?.();
      avisar({ fase: "pronto", feitas: de, de });
    } catch { paginas = null; avisar({ fase: "falhou", feitas, de }); }
  });
}

export async function apagarOffline() {
  if (!("caches" in window)) return;
  await fila;
  await Promise.all([PAGINAS, ARQUIVOS, IMAGENS].map((n) => caches.delete(n)));
  paginas = null;
}

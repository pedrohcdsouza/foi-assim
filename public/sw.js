// Entrega o jogo quando não há internet. O que fica guardado é decidido em src/jogo/offline.ts.
const PAGINAS = "foi-assim-paginas";
const ESPERA = 3500;

self.addEventListener("install", () => self.skipWaiting());
self.addEventListener("activate", (e) => e.waitUntil(self.clients.claim()));

const AVISO = `<!doctype html><html lang="pt-BR"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Foi Assim</title>
<body style="margin:0;min-height:100vh;display:grid;place-content:center;gap:16px;padding:32px;box-sizing:border-box;text-align:center;background:#0a222c;color:#fdeee0;font:18px/1.45 system-ui">
<h1 style="margin:0;font:400 38px/1.05 Georgia,serif;color:#ffd9ae">Sem internet</h1><p style="margin:0">Esta parte precisa de conexão.</p><a href="/" style="color:#ffd9ae">Voltar ao início</a></body></html>`;

// Rede primeiro. Se ela falhar ou demorar, usa a cópia guardada.
async function pagina(request, caminho) {
  const copia = await (await caches.open(PAGINAS)).match(caminho, { ignoreVary: true });
  const rede = fetch(request);
  try {
    if (!copia) return await rede;
    return await Promise.race([rede, new Promise((_, nao) => setTimeout(() => nao(new Error("demorou")), ESPERA))]);
  } catch {
    rede.catch(() => {});
    return copia ?? new Response(AVISO, { status: 503, headers: { "Content-Type": "text/html; charset=utf-8" } });
  }
}

// Troca de tela por dentro do site: se a rede travar, falha logo e o navegador abre a página guardada.
async function troca(request) {
  try { return await fetch(request, { signal: AbortSignal.timeout(ESPERA) }); } catch { return Response.error(); }
}

self.addEventListener("fetch", (e) => {
  const { request } = e;
  if (request.method !== "GET") return;
  const url = new URL(request.url);
  const daqui = url.origin === self.location.origin;
  if (request.mode === "navigate") {
    if (daqui && !url.pathname.startsWith("/auth/")) e.respondWith(pagina(request, url.pathname));
    return;
  }
  if (daqui && url.searchParams.has("_rsc") && (url.pathname === "/" || url.pathname === "/jogar")) { e.respondWith(troca(request)); return; }
  if ((daqui && url.pathname.startsWith("/_next/static/")) || /\.(webp|svg|png|webmanifest)$/.test(url.pathname))
    e.respondWith(caches.match(request, { ignoreVary: true, ignoreSearch: true }).then((r) => r ?? fetch(request)));
});

import type { Metadata, Viewport } from "next";
import "@fontsource/gloock/latin.css";
import "@fontsource/figtree/latin-500.css";
import "@fontsource/figtree/latin-700.css";
import "./estilo.css";

const descricao = "Uma morte estranha. Só um de vocês sabe a verdade. Jogo de mistério para dois ou mais, no celular.";
export const metadata: Metadata = {
  metadataBase: new URL(process.env.SITE_URL || "https://foiassim.pedrohcdsouza.com.br"),
  title: "Foi Assim", description: descricao,
  openGraph: { title: "Foi Assim", description: descricao, images: ["/compartilhar.jpg"], locale: "pt_BR", type: "website" },
};
export const viewport: Viewport = { themeColor: "#0a222c", width: "device-width", initialScale: 1, viewportFit: "cover" };

export default function Layout({ children }: { children: React.ReactNode }) {
  return <html lang="pt-BR"><body>{children}</body></html>;
}

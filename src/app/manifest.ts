import type { MetadataRoute } from "next";

export default function manifest(): MetadataRoute.Manifest {
  return {
    id: "/", name: "Foi Assim", short_name: "Foi Assim", lang: "pt-BR", start_url: "/", scope: "/", display: "standalone", orientation: "portrait",
    description: "Uma morte estranha. Só um de vocês sabe a verdade.", background_color: "#0a222c", theme_color: "#0a222c",
    icons: [
      { src: "/icone-192.png", sizes: "192x192", type: "image/png" }, { src: "/icone-512.png", sizes: "512x512", type: "image/png" },
      { src: "/icone-recorte.png", sizes: "512x512", type: "image/png", purpose: "maskable" },
    ],
  };
}

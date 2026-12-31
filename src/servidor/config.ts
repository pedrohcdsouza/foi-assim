import "server-only";

const numero = (nome: string, padrao: number) => {
  const v = Number(process.env[nome]);
  return Number.isFinite(v) && v > 0 ? Math.floor(v) : padrao;
};

/** beta: 4 cartas fixas em ciclo, sem login e sem IA. release: login, banco e geração. */
export const modo = (): "beta" | "release" => (process.env.FOI_ASSIM_MODO === "release" ? "release" : "beta");

export const config = () => ({
  cartasPorLote: 5,
  gerarQuandoRestarem: 2,
  orcamentoTokensMes: numero("IA_ORCAMENTO_TOKENS_MES", 1_000_000),
  lotesPorJogadorPorDia: numero("IA_LOTES_POR_JOGADOR_DIA", 3),
  /** Uma imagem custa dinheiro, não tokens. Este é o equivalente usado na conta do orçamento. */
  tokensPorImagem: numero("IA_TOKENS_POR_IMAGEM", 4_000),
  estimativaTexto: 60_000,
  modeloEscritor: process.env.IA_MODELO_ESCRITOR || "anthropic/claude-opus-5.6",
  modeloRevisor: process.env.IA_MODELO_REVISOR || "anthropic/claude-sonnet-5.6",
  modeloImagem: process.env.IA_MODELO_IMAGEM || "bytedance/seedream-5.5",
  temChaveIA: Boolean(process.env.AI_GATEWAY_API_KEY),
});

export function exigir(nome: string) {
  const v = process.env[nome];
  if (!v) throw new Error(`Falta a variável de ambiente ${nome}. Veja o arquivo .env.example.`);
  return v;
}

/** Endereço fixo, para que ninguém desvie o login com um cabeçalho Host falso. */
export const enderecoSite = () => (process.env.SITE_URL || "https://foiassim.pedrohcdsouza.com.br").replace(/\/$/, "");

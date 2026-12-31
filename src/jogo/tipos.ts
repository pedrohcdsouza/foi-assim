export type Carta = {
  id: string; numero: number; titulo: string;
  tipo: "assassinato" | "acidente" | "azar" | "desastre";
  dificuldade: "facil" | "medio" | "dificil";
  frente: string; resposta: string; comoFoi: string;
  fatos: string[]; dicas: string[]; imagem: string; imagemAlt: string;
};
export type EstadoJogo = { carta: Carta | null; restantes: number; total: number };
export type RespostaBaralho = { cartas: Carta[]; total: number; jogadas: number; aviso?: "gerando" | "sem_cartas" };

/** A carta aberta ainda não conta como jogada. */
export const contar = (e: EstadoJogo) => ({ total: e.total, jogadas: e.total - e.restantes - (e.carta ? 1 : 0) });

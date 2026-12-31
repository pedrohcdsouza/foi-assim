export type Carta = {
  id: string; numero: number; titulo: string;
  tipo: "assassinato" | "acidente" | "azar" | "desastre";
  dificuldade: "facil" | "medio" | "dificil";
  frente: string; resposta: string; comoFoi: string;
  fatos: string[]; dicas: string[]; imagem: string; imagemAlt: string;
};
export type EstadoJogo = { carta: Carta | null; restantes: number; total: number; aviso?: "gerando" | "sem_cartas" };

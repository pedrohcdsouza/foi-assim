import { z } from "zod";

/** Saídas estruturadas. Tudo o que a IA devolve passa por aqui antes de virar carta. */

export const CAUSAS = [
  "estrangulamento", "asfixia", "envenenamento", "esfaqueamento", "tiro", "queda", "colisao", "atropelamento",
  "afogamento", "incendio", "explosao", "eletrocussao", "esmagamento", "hipotermia", "calor", "desidratacao",
  "hemorragia", "animal", "alergia", "maquina", "desabamento", "gas", "infeccao", "outra",
] as const;

export const VIRADAS = [
  "disfarce_desfeito", "real_confundido_com_encenacao", "alibi_volta_contra_o_dono", "multidao_causa_o_desastre",
  "rotina_quebrada", "boa_acao_com_consequencia", "vitima_errada", "identidade_trocada", "objeto_com_outro_uso",
  "aviso_ignorado", "aviso_mal_entendido", "tempo_errado", "economia_que_saiu_cara", "vinganca_acidental",
  "mentira_que_virou_verdade", "seguranca_que_matou", "culpado_se_entrega_sem_querer", "coincidencia_em_cadeia",
  "vitima_ja_estava_morta", "salvo_pelo_defeito", "ordem_cumprida_ao_pe_da_letra", "fama_ou_vaidade",
  "traducao_ou_leitura_errada", "outra",
] as const;

const texto = (min: number, max: number) => z.string().trim().min(min).max(max);

export const EsquemaCarta = z.object({
  titulo: texto(3, 26).describe("2 a 4 palavras, irônico, sem entregar a resposta"),
  tipo: z.enum(["assassinato", "acidente", "azar", "desastre"]),
  dificuldade: z.enum(["facil", "medio", "dificil"]),
  frente: texto(30, 130).describe("1 ou 2 frases. Verdadeira, intrigante e sem entregar a resposta"),
  resposta: texto(30, 110).describe("O que aconteceu, em uma frase direta"),
  comoFoi: texto(120, 330).describe("Em ordem cronológica, frases curtas, sem metáforas"),
  fatos: z.array(texto(8, 44)).length(3).describe("Os 3 fatos que o jogador precisa descobrir"),
  dicas: z.array(texto(10, 70)).length(2).describe("Ajudam sem entregar"),
  causa: z.enum(CAUSAS),
  virada: z.enum(VIRADAS),
  objetoChave: texto(3, 40).describe("O objeto ou elemento em torno do qual a história gira"),
  resumoUnico: texto(40, 220).describe("A história inteira em uma frase, para comparar com as outras"),
});
export type CartaGerada = z.infer<typeof EsquemaCarta>;
export const EsquemaLote = z.object({ cartas: z.array(EsquemaCarta).min(1).max(8) });

export const EsquemaRevisao = z.object({
  avaliacoes: z.array(z.object({
    indice: z.number().int().min(0),
    repetida: z.boolean().describe("Mesma ideia central de uma carta existente ou de outra candidata"),
    pareceCom: z.string().nullable(),
    logicaFecha: z.boolean().describe("A resposta explica tudo o que a frente afirma, sem furos"),
    frenteEntregaResposta: z.boolean(),
    respeitaLimites: z.boolean(),
    motivo: z.string(),
  })),
});

/** O padrão visual aprovado mora em prompts.ts. A IA só preenche o que muda de uma carta para outra. */
export const EsquemaCena = z.object({
  place: texto(10, 160).describe("Where the scene happens"),
  timeOfDay: z.enum(["sunset", "night", "dawn", "stormy dusk"]),
  hero: texto(10, 180).describe("The one object or action that dominates the middle of the picture"),
  foreground: texto(10, 160).describe("Large prop close to the camera"),
  characters: z.array(z.object({
    role: texto(3, 60), pose: texto(5, 120), clothing: texto(3, 100),
  })).max(5).describe("Adults only. Seen from behind, from afar or in silhouette"),
  details: z.array(texto(4, 80)).min(3).max(6).describe("Small period details that reward a second look"),
  warmLight: texto(5, 100).describe("Source of the coral and peach light"),
  coolLight: texto(5, 100).describe("Source of the petrol teal light"),
  mustNotShow: z.array(texto(4, 100)).min(1).max(5).describe("Everything that would give the answer away"),
  altPtBr: texto(20, 200).describe("Descrição da imagem em português, sem entregar a resposta"),
});
export type Cena = z.infer<typeof EsquemaCena>;
export const EsquemaCenas = z.object({ cenas: z.array(EsquemaCena).min(1).max(8) });

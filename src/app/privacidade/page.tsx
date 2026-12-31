import type { Metadata } from "next";
import Link from "next/link";

export const metadata: Metadata = { title: "Política de Privacidade | Foi Assim" };
export default function Privacidade() {
  return (
    <main className="documento">
      <Link href="/">Foi Assim</Link>
      <h1>Política de Privacidade</h1>
      <p>Válida a partir de 31 de dezembro de 2026.</p>
      <p>O Foi Assim é um jogo de cartas de mistério em foiassim.pedrohcdsouza.com.br, mantido por Pedro Souza. Esta página explica quais dados o jogo usa e por quê.</p>
      <h2>Dados que usamos</h2>
      <ul>
        <li><strong>Da sua conta do Google:</strong> nome, e-mail, endereço da foto de perfil e o identificador da conta. O jogo não recebe sua senha nem acessa seus e-mails, contatos ou arquivos.</li>
        <li><strong>Do jogo:</strong> as cartas que você já jogou, a carta aberta e a data em que cada uma foi concluída.</li>
        <li><strong>No seu celular:</strong> para funcionar sem internet, o navegador guarda as cartas que você ainda não jogou, as imagens, seu nome, seu progresso e a preferência de som. As cartas, as páginas e o progresso são apagados quando você toca em Sair.</li>
        <li><strong>Técnicos:</strong> os serviços de hospedagem e login registram dados como endereço IP, navegador e horário de acesso, para funcionamento e segurança.</li>
      </ul>
      <h2>Para que usamos</h2>
      <p>Para identificar você, mostrar seu nome, guardar seu progresso, não repetir cartas e proteger o jogo contra abuso. Não vendemos seus dados, não mostramos anúncios e não usamos seus dados para treinar inteligência artificial.</p>
      <h2>Com quem compartilhamos</h2>
      <p>Só com os serviços que fazem o jogo funcionar: Google (login), Supabase (login e banco de dados, em São Paulo) e Vercel (hospedagem, com servidores nos Estados Unidos). Por isso, alguns dados podem ser processados fora do Brasil.</p>
      <h2>Cookies</h2>
      <p>Usamos apenas os cookies necessários para manter você conectado. Não há cookies de publicidade.</p>
      <h2>Por quanto tempo guardamos</h2>
      <p>Enquanto sua conta existir. Quando você pede a exclusão, apagamos a conta e o progresso. Registros técnicos dos serviços podem durar mais algum tempo, pelo prazo de cada um.</p>
      <h2>Seus direitos</h2>
      <p>Pela Lei Geral de Proteção de Dados, você pode pedir acesso, correção ou exclusão dos seus dados, ou retirar seu consentimento. Você também pode remover o acesso do jogo nas <a href="https://myaccount.google.com/connections">conexões da sua conta do Google</a>.</p>
      <h2>Idade</h2>
      <p>O jogo é para maiores de 18 anos. Se soubermos que uma conta é de alguém mais novo, ela será excluída.</p>
      <h2>Contato</h2>
      <p>Escreva para o e-mail de suporte que aparece na tela de login do Google ao tocar no nome do aplicativo. Se esta política mudar, a nova versão será publicada aqui com outra data.</p>
      <p><Link href="/termos">Termos de Serviço</Link></p>
    </main>
  );
}

import type { Metadata } from "next";
import Link from "next/link";

export const metadata: Metadata = { title: "Termos de Serviço | Foi Assim" };
export default function Termos() {
  return (
    <main className="documento">
      <Link href="/">Foi Assim</Link>
      <h1>Termos de Serviço</h1>
      <p>Válidos a partir de 31 de dezembro de 2026.</p>
      <p>Ao entrar no Foi Assim, você concorda com estes termos.</p>
      <h2>O jogo</h2>
      <p>O Foi Assim é um jogo de cartas de mistério, gratuito e mantido por Pedro Souza. Uma pessoa lê a história e as outras tentam descobrir o que aconteceu.</p>
      <h2>Conteúdo adulto</h2>
      <p>As cartas falam de mortes, crimes e acidentes, com violência e humor negro. O jogo é só para maiores de 18 anos.</p>
      <p>As histórias são ficção. Qualquer semelhança com pessoas ou fatos reais é coincidência. Nada nelas é orientação ou incentivo a qualquer ato perigoso.</p>
      <h2>Sua conta</h2>
      <p>O acesso é feito com sua conta do Google. Você é responsável pelo uso dela e pode pedir a exclusão do seu cadastro a qualquer momento.</p>
      <h2>O que não é permitido</h2>
      <ul>
        <li>Tentar acessar dados de outras pessoas ou burlar os limites do jogo.</li>
        <li>Usar programas para sobrecarregar o serviço ou copiar as cartas em massa.</li>
        <li>Republicar ou vender as cartas, as imagens ou a marca sem autorização.</li>
      </ul>
      <h2>Inteligência artificial</h2>
      <p>Textos e imagens do jogo são criados com ajuda de inteligência artificial.</p>
      <h2>Disponibilidade</h2>
      <p>O jogo é oferecido como está. Ele pode mudar, ficar fora do ar ou ser encerrado, e não garantimos que sempre haverá cartas novas. Nada aqui limita os direitos que a lei brasileira garante a você.</p>
      <h2>Contas bloqueadas</h2>
      <p>Podemos suspender contas que descumprirem estes termos.</p>
      <h2>Contato</h2>
      <p>Escreva para o e-mail de suporte que aparece na tela de login do Google ao tocar no nome do aplicativo. Se os termos mudarem, a nova versão será publicada aqui com outra data. Vale a lei brasileira.</p>
      <p><Link href="/privacidade">Política de Privacidade</Link></p>
    </main>
  );
}

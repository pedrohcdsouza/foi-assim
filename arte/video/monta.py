import json
d=json.load(open('dom.json')); d={k:v.replace('/est.webp','est.webp').replace(' inert=""','') for k,v in d.items()}
arts=['luz-no-fim-do-mar','servico-bem-feito','melhor-da-noite','agua-fresca','ate-que-a-morte','esconderijo-perfeito','felizes-para-sempre','abracadabra','vida-selvagem','boa-vizinhanca','entre-dois-andares','luto-profundo','enfim-silencio','que-horas-sao','cheguei-bem']
eye='<svg viewBox="0 0 220 18" class="enf" fill="none" stroke="#e9b071" stroke-width="1.5"><path d="M0 9H84M136 9H220M92 9C100 0 120 0 128 9 120 18 100 18 92 9Z"/><circle cx="110" cy="9" r="3.4" fill="#e9b071" stroke="none"/></svg>'
html=f'''<!doctype html><html lang="pt-BR"><meta charset="utf-8"><link rel="stylesheet" href="estilo.css"><style>
@font-face{{font-family:Gloock;src:url(g.woff2)}}@font-face{{font-family:Figtree;font-weight:500;src:url(figtree-latin-500-normal.woff2)}}@font-face{{font-family:Figtree;font-weight:700;src:url(figtree-latin-700-normal.woff2)}}
html,body{{height:960px}}body{{display:block!important;width:540px;overflow:hidden;background:#061820}}*{{transition:none!important;animation:none!important}}
.s{{position:absolute;inset:0;overflow:hidden;opacity:0}}.bg{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}}
.sh{{position:absolute;inset:0}}.leg{{position:absolute;left:34px;right:34px;text-align:center;font:400 40px/1.1 Gloock;color:#ffd9ae;text-wrap:balance;text-shadow:0 2px 20px #000}}
.hook{{top:330px;font-size:62px;line-height:1.04}}.enf{{width:250px}}
.fone{{position:absolute;left:75px;top:172px;width:390px;height:844px;transform-origin:50% 0}}.fone .tela{{position:absolute;inset:0;width:390px;height:844px!important;min-height:0;border-radius:30px;box-shadow:0 24px 70px #000c,0 0 0 2px #e9b07155}}
.fone .face{{visibility:visible;border-radius:30px}}.fone .selo{{z-index:6}}
.dedo{{position:absolute;width:54px;height:54px;border-radius:50%;background:#fff7;border:2.5px solid #fff;z-index:20;margin:-27px}}
.b{{position:absolute;max-width:400px;padding:17px 24px;border-radius:24px;font:700 27px/1.2 Figtree;box-shadow:0 8px 30px #0009}}.p{{left:34px;background:#fdeee0;color:#2a0d12;border-bottom-left-radius:6px}}.r{{right:34px;font:400 40px/1 Gloock;color:#fff;border-bottom-right-radius:6px;padding:14px 32px 18px}}
.m{{position:absolute;width:172px;height:280px;object-fit:cover;border-radius:12px;box-shadow:0 0 0 2px #e9b071,0 8px 26px #000a}}
.btn{{position:absolute;left:44px;right:44px;top:648px;height:84px;display:grid;place-items:center;border-radius:9px;border:1px solid #ffe6c4;background:linear-gradient(#ffd9a4,#dc9a5a);color:#2a0d12;font:700 25px/1 Figtree;box-shadow:0 8px 30px #000a}}
.lg{{position:absolute;width:150px;height:150px;left:195px;top:196px;border-radius:34px;box-shadow:0 8px 34px #000a,0 0 0 2px #e9b07188}}
.peq{{position:absolute;left:30px;right:30px;text-align:center;font:500 21px/1.35 Figtree;color:#fdeee0;text-shadow:0 1px 10px #000}}
</style><body>
<div class="s" id="s0"><img class="bg" id="h0" src="cartas/servico-bem-feito.webp"><img class="bg" id="h1" src="cartas/luz-no-fim-do-mar.webp"><img class="bg" id="h2" src="cartas/abracadabra.webp"><div class="sh" style="background:radial-gradient(#0618209c,#06182040 60%,#061820c0)"></div><div class="leg hook" id="k0">Uma morte estranha.</div><div class="leg hook" id="k1">Só um de vocês sabe a verdade.</div></div>
<div class="s" id="s1"><img class="bg" id="ini" src="inicio.webp"><div class="sh" style="background:linear-gradient(#061820c0,#0618200a 45%,#061820c0)"></div><div id="tit" style="position:absolute;top:66px;left:0;right:0;text-align:center"><div style="font:400 108px/.84 Gloock;color:#ffd9ae;letter-spacing:-2px;text-shadow:0 4px 30px #000a">Foi<br>assim?</div><div style="margin-top:16px">{eye}</div></div><div class="leg" id="sub" style="bottom:96px;font-size:36px">O jogo de mistério para jogar com os amigos</div></div>
<div class="s" id="s2"><img class="bg" src="est.webp" style="filter:blur(22px) brightness(.38);transform:scale(1.15)"><div class="leg" id="l1" style="top:54px">Alguém lê a carta em voz alta</div><div class="leg" id="l2" style="top:54px">Só essa pessoa vê o verso</div><div class="leg" id="l4" style="top:54px">Cada descoberta acende uma vela</div>
<div class="fone" id="fone"><div class="tela mesa"><div id="F" class="carta">{d['frente0']}</div>{"".join(f'<div id="V{k}" class="carta">{d[f"verso{k}"]}</div>' for k in range(4))}<div id="S0">{d['selo0']}</div><div id="S1">{d['selo1']}</div>{d['moldura']}</div><div class="dedo" id="dedo"></div></div></div>
<div class="s" id="s4"><img class="bg" id="est" src="est.webp"><div class="sh" style="background:linear-gradient(#061820d0,#06182070 40%,#061820c8)"></div><div class="leg" id="l3" style="top:80px">Os outros perguntam.<br>Só vale sim ou não.</div>
<div class="b p" id="q0" style="top:262px">Alguém matou esse homem?</div><div class="b r" id="r0" style="top:352px;background:#97202f">Não</div><div class="b p" id="q1" style="top:462px">O relógio tem a ver com isso?</div><div class="b r" id="r1" style="top:586px;background:#1f7a5c">Sim</div><div class="b p" id="q2" style="top:696px">Ele ouviu o trem?</div><div class="b r" id="r2" style="top:786px;background:#97202f">Não</div></div>
<div class="s" id="s6"><div id="grade">{"".join(f'<img class="m" src="cartas/{a}.webp" style="left:{-9+(i%3)*186}px;top:{(i//3)*296}px">' for i,a in enumerate(arts))}</div><div class="sh" style="background:radial-gradient(#061820e8 30%,#061820a0)"></div><img class="lg" id="lg" src="logo.png"><div class="leg" id="f1" style="top:384px;font-size:84px;line-height:.9">Foi assim?</div><div class="leg" id="f2" style="top:494px;font-size:35px;line-height:1.18;color:#fdeee0">24 mistérios.<br>Nenhum se repete.</div><div class="btn" id="bt">foiassim.pedrohcdsouza.com.br</div><div class="peq" id="f3" style="top:762px">Grátis, direto no celular.<br>Para maiores de 18 anos.</div></div>
<div class="sh" id="preto" style="background:#061820;z-index:99;opacity:0"></div>
<script>
const $=i=>document.getElementById(i),C=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),e=x=>1-Math.pow(1-C(x),3),bk=x=>{{x=C(x);const c=1.4;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)}},io=x=>{{x=C(x);return x*x*(3-2*x)}};
const op=(i,o)=>$(i).style.opacity=o,tr=(i,t)=>$(i).style.transform=t,sobe=(i,t,t0,d=.45,s=0)=>{{const k=e((t-t0)/d);op(i,C((t-t0)/.25)*(s?1-C((t-s)/.22):1));tr(i,`translateY(${{(1-k)*26}}px)`)}},pop=(i,t,t0)=>{{op(i,C((t-t0)/.12));tr(i,`scale(${{.6+.4*bk((t-t0)/.35)}})`)}};
window.T={{hook:0,tit:3.6,frente:6.8,verso:11.6,perg:16.4,velas:22.8,fim:28.2,total:33.6}};
window.quadro=t=>{{
 op('s0',t<3.6?1:0);op('s1',t>=3.6&&t<6.8?1:0);op('s2',(t>=6.8&&t<16.4)||(t>=22.8&&t<28.2)?1:0);op('s4',t>=16.4&&t<22.8?1:0);op('s6',t>=28.2?1:0);
 [0,1.2,2.4].forEach((a,i)=>{{op('h'+i,t>=a&&(i==2||t<a+1.2)?1:0);tr('h'+i,`scale(${{1.06+.07*(t-a)}})`)}});
 sobe('k0',t,.15,.4,1.75);sobe('k1',t,2.0,.4);
 tr('ini',`translateY(62px) scale(${{1.29-.045*(t-3.6)}})`);{{const k=e((t-3.75)/.7);op('tit',C((t-3.75)/.4));tr('tit',`scale(${{1.12-.12*k}})`)}}sobe('sub',t,4.6);
 const v=t>=22.8;sobe('l1',t,7.05,.45,11.5);sobe('l2',t,12.1);if(v)op('l2',0);sobe('l4',t,22.95);
 const ent=v?1:e((t-6.8)/.7);tr('fone',`translateY(${{(1-ent)*420}}px) scale(${{.9*(v?1:1)}})`);
 const vira=t<11.95?0:io((t-11.95)/.5),A=v?1:vira,ang=A<.5?A*180:(A-1)*180;let n=v?(t<24.1?0:t<25.0?1:t<25.9?2:3):0;
 op('F',A<.5?1:0);$('F').firstElementChild.style.transform=`perspective(1400px) rotateY(${{ang}}deg)`;
 for(let k=0;k<4;k++){{op('V'+k,A>=.5&&n==k?1:0);$('V'+k).firstElementChild.style.transform=`perspective(1400px) rotateY(${{ang}}deg)`}}
 op('S0',A<.5?1:0);op('S1',A<.5?0:1);
 // dedo
 let px=195,py=760,o=0,pr=0;const toque=a=>{{if(t>a-.6&&t<a+.45){{o=C((t-a+.6)/.25)*(1-C((t-a-.2)/.25));pr=Math.max(0,1-Math.abs(t-a)/.14);return 1}}}};
 if(toque(11.9)){{px=195+60*(1-e((t-11.3)/.5));py=748+50*(1-e((t-11.3)/.5))}}
 [24.1,25.0,25.9].forEach((a,i)=>{{if(t>a-.45&&t<a+.45){{o=C((t-a+.45)/.2)*(1-C((t-a-.2)/.25));pr=Math.max(0,1-Math.abs(t-a)/.14);const r=window.fy[i];px=70;py=r+20*(1-e((t-a+.45)/.4))}}}});
 $('dedo').style.left=px+'px';$('dedo').style.top=py+'px';op('dedo',o);tr('dedo',`scale(${{1-.28*pr}})`);
 tr('est',`scale(${{1.05+.018*(t-16.4)}})`);sobe('l3',t,16.55);[[0,17.4,18.25],[1,19.15,20.0],[2,20.85,21.6]].forEach(([i,a,b])=>{{pop('q'+i,t,a);pop('r'+i,t,b)}});
 tr('grade',`translateY(${{-30-32*(t-28.2)}}px) rotate(-4deg) scale(1.18)`);pop('lg',t,28.45);sobe('f1',t,28.75);sobe('f2',t,29.2);pop('bt',t,29.75);sobe('f3',t,30.2);
 let b=0;for(const c of [3.6,6.8,16.4,22.8,28.2])b=Math.max(b,1-Math.abs(t-c)/.13);b=Math.max(b,1-t/.2,(t-33.2)/.4);op('preto',C(b));
}};
window.pronto=(async()=>{{await document.fonts.ready;await Promise.all([...document.images].map(i=>i.decode()));quadro(23);window.fy=[...document.querySelectorAll('#V0 .fato')].map(f=>{{const r=f.getBoundingClientRect(),p=$('fone').getBoundingClientRect();return (r.top+r.height/2-p.top)/.9}});quadro(0);return fy}})();
</script></body></html>'''
open('v.html','w').write(html)

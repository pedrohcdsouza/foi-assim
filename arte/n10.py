from kit import *
world('#c98a78',.22); ceu(sol=(-2.5,8,3.2)); morros(52,2.2,1.4,'#7c4a5c',5); morros(42,.6,.9,'#5b3c50',1)
gr=mat('gr','#4b7a54',.95,bump=.5,scale=9,var=.35); chao(gr,40,5,50,.04,-.05)
par=mat('pa','#2a6a72',.85,bump=.3,scale=6,var=.25); madeira(2.9,5); sala(2.9,5,4,par,(-.85,.85,0,2.75))
# folha da porta aberta para dentro, a esquerda
box(-.87,-.80,3.45,5,.03,2.7,red,.02)
for z in(.25,1.55): box(-.80,-.785,3.6,4.85,z,z+1.0,red,.03)
lathe([(0,0),(.03,.02),(.045,.05),(0,.08)],gold,20,loc=(-.79,3.58,1.25),rot=(0,math.pi/2,0))
# senhora na varanda, de costas
X,Y,Z=fig(.12,6.4,mat('ves','#7a5a86',.8),.93,'down',0,mat('br','#d8d0c6',.7),True); sdf(lambda P:ell(P,(0,0,0),(.07,.065,.07)),(-.1,-.1,-.1),(.1,.1,.1),.012,mat('br2','#d8d0c6',.7),loc=(X,Y-.12,Z+.07))
box(-2,2,5.2,7.4,-.05,0,pew,.02)
for x in(-1.7,1.7): lathe([(.07,0),(.06,2.9)],ivory,20,loc=(x,7.2,0)); vaso(x*.75,6.9,0,1.5,red)
# caminho e cerca
for i in range(14): x=-7+i*1.05; lathe([(.05,0),(.05,1.0),(0,1.1)],ivory,10,loc=(x,11,0)) if abs(x)>1 else None
for z in(.45,.85): box(-7,-1.1,10.97,11.03,z,z+.07,ivory,.01); box(1.1,7,10.97,11.03,z,z+.07,ivory,.01)
random.seed(3)
for i in range(6): x,y=random.uniform(3,14)*random.choice([-1,1]),random.uniform(16,34); lathe([(.2,0),(.15,1.5)],wood,12,loc=(x,y,0)); sdf(lambda P:smin(*[ell(P,(random.Random(i*9+k).uniform(-.8,.8),0,random.Random(i*5+k).uniform(-.5,.7)),(1.0,.9,.8)) for k in range(5)],k=.4),(-2.2,-1.4,-1.7),(2.2,1.4,2),.13,leaf,loc=(x,y,2.6))
# parede: fotos, relogio, cabideiro
for x,z,w,h in((-2.0,2.3,.32,.42),(-1.45,2.0,.22,.28),(1.5,2.4,.26,.34),(2.15,2.15,.34,.44),(1.55,1.65,.2,.25)): box(x-w,x+w,4.93,4.99,z-h,z+h,gold,.02); box(x-w+.06,x+w-.06,4.9,4.94,z-h+.06,z+h-.06,ivory,0); sdf(lambda P:np.minimum(ell(P,(0,0,.1),(.08,.03,.1)),ell(P,(0,0,-.16),(.18,.03,.17))),(-.25,-.05,-.36),(.25,.05,.24),.02,dark,loc=(x,4.9,z))
# mesinha com pano e lata de polimento
box(-.7,.7,1.35,1.95,.74,.81,wood,.03)
for x in(-.6,.6):
    for y in(1.45,1.85): lathe([(.035,0),(.055,.35),(.035,.74)],wood,14,loc=(x,y,0))
lathe([(0,0),(.12,0),(.12,.09),(0,.09)],gold,40,loc=(-.3,1.65,.81)); lathe([(0,0),(.125,0),(.125,.03),(0,.03)],red,40,loc=(-.02,1.55,.83),rot=(.35,0,0))
V=[];F=[];n=40
for i in range(n+1):
    for j in range(n+1): x=-.27+.54*i/n;y=-.2+.4*j/n; V.append((x,y,.03+.03*math.sin(x*17+y*6)*math.cos(y*19)+.02*math.sin(x*31)))
for i in range(n):
    for j in range(n): F.append((i*(n+1)+j,(i+1)*(n+1)+j,(i+1)*(n+1)+j+1,i*(n+1)+j+1))
obj('pano',V,F,mat('pano','#e0a08a',.9,bump=.3,scale=60),True,(.35,1.65,.81),(0,0,.4))
rug=mat('ru','#8b3a3f',.95,bump=.4,scale=50,var=.3); box(-.95,.95,2.4,4.6,0,.015,rug,0)
for q in range(2): m=.1+.12*q; tube([(-.95+m,2.4+m,.018),(.95-m,2.4+m,.018),(.95-m,4.6-m,.018),(-.95+m,4.6-m,.018)],.009,gold,close=True)
box(1.7,2.6,3.6,4.3,.4,.55,teal,.06); box(1.7,2.6,4.2,4.4,.4,1.35,teal,.06); 
raio(14,-73,4); frio(e=240); lados(180,2.2,2.5,3.7); foco((.5,0,3.7),(0,1.65,.85),110,'#ffe0b8',.4); nevoa(2.9,5,4,.012); fim((0,-1.65,1.9),(0,4,1.38),53)

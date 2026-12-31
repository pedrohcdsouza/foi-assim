from kit import *
world('#17505e',.13); par=mat('pa','#5d9298',.25,bump=.05,scale=6,var=.1); rej=mat('rj','#2b5c66',.8)
azulejo(3,6,mat('p1','#8fb0ac',.2,var=.12,scale=5),mat('p2','#2f5f68',.2,var=.2,scale=5),.5); sala(3,6,4.2,rej,(-.8,.8,0,2.8))
for s in(-1,1):
    for i in range(9):
        for j in range(8):
            x=s*(.95+i*.24)
            if abs(x)<2.98: box(min(x,x+s*.225),max(x,x+s*.225),5.955,5.99,.18+j*.24,.18+j*.24+.225,par,.006)
box(-5,5,10,10.1,-1,6,mat('cr','#ff9560',1,emit=1.7),0).visible_shadow=False
# gavetas na lateral
for s in(-1,1):
    for i in range(3):
        for j in range(3): y=2.2+i*1.15; z=.25+j*.85; xx=s*2.99; box(min(xx,xx-s*.05),max(xx,xx-s*.05),y,y+1.08,z,z+.78,steel,.02); box(min(xx-s*.05,xx-s*.1),max(xx-s*.05,xx-s*.1),y+.4,y+.68,z+.36,z+.42,gold,.01)
# maca com lencol
box(-1.05,1.05,2.2,2.95,.78,.84,steel,.02)
for x in(-.9,.9):
    for y in(2.3,2.85): tube([(x,y,.1),(x,y,.8)],.022,steel); lathe([(0,0),(.055,.0),(.055,.03),(0,.03)],black,20,loc=(x,y+.015,.055),rot=(math.pi/2,0,0))
V=[];F=[];n=130
def alt(x,y):
    d=(y-2.57); h=.26*math.exp(-((x+.78)/.13)**2-(d/.13)**2)+.24*math.exp(-((x+.35)/.33)**4-(d/.24)**2)+.16*math.exp(-((x-.3)/.5)**4-(d/.2)**2)+.25*math.exp(-((x-.84)/.07)**2-(d/.15)**2); return h
for i in range(n+1):
    for j in range(n+1):
        x=-1.16+2.32*i/n; y=2.02+1.1*j/n; e=max(0,abs(x)-1.06,abs(y-2.57)-.39); V.append((x,y,.855+alt(x,y)-e*4+.008*math.sin(x*22+y*9)+(.03*math.sin(x*25) if e>.02 else 0)))
for i in range(n):
    for j in range(n): F.append((i*(n+1)+j,(i+1)*(n+1)+j,(i+1)*(n+1)+j+1,i*(n+1)+j+1))
obj('lencol',V,F,white)
# viuva e legista
X,Y,Z=fig(-.45,3.75,black,.97,'down',math.pi-.1,None,True); lathe([(0,.2),(.1,.19),(.115,.09),(.27,.05),(.28,.04),(0,.04)],black,40,loc=(X,Y,Z)); lathe([(.12,.08),(.2,-.02),(.2,-.18)],teia:=mat('veu','#120f18',.8),50,lambda a,z:.05*math.sin(12*a),loc=(X,Y,Z)); teia.node_tree.nodes['Principled BSDF'].inputs['Alpha'].default_value=.55
fig(.6,3.85,white,1.05,'down',math.pi+.15,pew); lathe([(.3,.32),(.26,.7),(.21,1.05),(.22,1.35),(.1,1.47)],white,50,lambda a,z:.03*math.sin(7*a),loc=(.6,3.85,0),sy=.8)
# luminaria cirurgica
tube([(0,2.6,4.2),(0,2.6,3.2)],.03,steel); lathe([(.05,3.22),(.42,3.12),(.46,3.02),(.4,3.04),(0,3.08)],steel,60,loc=(0,2.6,0))
for k in range(6): a=k*math.pi/3; lathe([(0,0),(.09,0),(0,.01)],warmm,24,loc=(.26*math.cos(a),2.6+.26*math.sin(a),3.02))
foco((0,2.6,3.0),(0,2.57,.8),560,'#ffe6c8',1.2)
# carrinho em primeiro plano
box(-.95,.1,.95,1.4,.8,.83,steel,.015); 
for x in(-.88,.03): tube([(x,1.0,0),(x,1.0,.8)],.018,steel)
lathe([(0,0),(.13,0),(.19,.06),(.185,.06),(.12,.01),(0,.01)],steel,50,loc=(-.65,1.18,.83)); 
for k in range(4): tube([(-.3+k*.08,1.05,.84),(-.3+k*.08,1.32,.84)],.008,steel)
vaso(1.15,1.5,0,2.2,teal); clock(-1.75,5.93,3.3,.3,3,20)
raio(10,-76,0,'#ffa066'); frio(e=230); lados(150,2.4,2.4,3.9); nevoa(3,6,4.2,.012); fim((0,-1.65,2.0),(0,4,1.38),53)

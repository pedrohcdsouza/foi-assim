from kit import *
world('#17505e',.12); par=mat('pa','#2c6d78',.6,bump=.25,scale=5,var=.35); clara=mat('cl','#5f9aa0',.6,bump=.1,scale=8); azulejo(3.2,6,mat('p1','#5d7f80',.35,bump=.2,scale=6,var=.25),mat('p2','#4a6c70',.35,bump=.2,scale=6,var=.25),.6); sala(3.2,6,4.3,par,(.45,2.25,0,2.9))
box(-6,8,14,14.1,-1,8,sunm,0).visible_shadow=False; morros(13.5,.7,.35,'#a85a50',2)
for i in range(18): z=.16*i; box(-3.2,.35,5.95,6.0,.0+z*0,.0,par,0) if False else None
box(-3.2,.34,5.93,6.0,1.05,1.13,red,.01)
# lugar claro da placa, pregos e poeira
box(-2.0,-.55,5.955,5.985,1.75,2.75,clara,.02)
for x in(-1.93,-.62):
    for z in(1.82,2.68): lathe([(0,0),(.022,.004),(.016,.03),(0,.035)],steel,12,loc=(x,5.95,z),rot=(math.pi/2,0,0))
tube([(-1.27,5.95,2.68),(-1.27,5.87,2.66)],.014,steel)
foco((-1.2,2.8,4.1),(-1.27,6,2.25),620,'#ffe0b0',.5)
tube([(-1.25,3.2,4.3),(-1.25,3.2,3.75)],.012,black); lathe([(.03,3.8),(.24,3.56),(.25,3.53),(.22,3.55)],red,40,loc=(-1.25,3.2,0)); lathe([(0,3.62),(.05,3.58),(0,3.5)],warmm,20,loc=(-1.25,3.2,0))
# homem indo embora com algo embaixo do braco
X,Y,Z=fig(1.25,7.9,dark,1.05,'down',-.08,None,False,red); box(-.06,.06,-.42,.42,-.3,.3,wood,.02,loc=(1.25+.33,7.9,1.05),rot=(.12,.1,0))
# aventais, botas, pia
for i in range(4): x=-2.75+i*.0; 
box(-3.1,-2.2,5.9,5.98,2.0,2.1,wood,.01)
for i,m in enumerate((white,red,white)): curtain(-3.02+i*.3,-2.8+i*.3,5.82,.75,2.0,m,26,.03)
for i in range(3):
    for dx in(0,.16): sdf(lambda P:smin(cap(P,(0,.1,.05),(0,-.1,.05),.055),cap(P,(0,.1,.05),(0,.11,.34),.062,.07),k=.04),(-.1,-.2,-.02),(.1,.22,.44),.014,[gold,teal,black][i],loc=(-1.85+i*.55+dx,5.55,0),rot=(0,0,math.pi))
box(-1.3,1.3,1.5,2.2,.8,.87,steel,.02)
for x in(-1.2,1.2):
    for y in(1.6,2.1): tube([(x,y,0),(x,y,.8)],.028,steel)
box(-1.2,1.2,1.6,2.1,.25,.28,steel,.01)
for i,(x,m) in enumerate(((-.85,gold),(-.35,teal),(.2,red))): box(x-.2,x+.2,1.62,2.05,.87,1.1,m,.03)
sdf(lambda P:smin(ell(P,(0,0,.02),(.07,.09,.025)),*[cap(P,(-.045+i*.03,-.06,.02),(-.05+i*.034,-.17,.02),.016) for i in range(4)],cap(P,(.06,0,.02),(.12,-.06,.02),.018),k=.015),(-.12,-.22,-.02),(.17,.13,.07),.009,white,loc=(.72,1.8,.88)); 
tube([(.95,1.75,.885),(1.12,2.0,.885)],.02,red); tube([(1.12,2.0,.885),(1.2,2.12,.885)],.012,steel); 
box(2.45,3.1,5.2,5.9,0,2.1,teal,.03); box(2.5,2.74,5.17,5.21,.1,2.0,teal,.01); clock(-.1,5.96,3.45,.27,6,2)
raio(14,-74,2); frio(e=230); lados(170,2.5,2.6,4.0); nevoa(3.2,6,4.3,.012); fim((-.1,-1.75,1.95),(-.12,4,1.5),53)

import sys; from lib import *
reset(); from common import *
world('#17505e',.12)
wall=mat('wa','#24616b',.85,bump=.6,scale=7,var=.4); conc=mat('cc','#4c6466',.6,bump=.4,scale=6,var=.3); yel=mat('yl','#d9973f',.4,bump=.15,scale=14,var=.35); rust=mat('rs','#8a4a30',.8,bump=.4,scale=12,var=.5)
for i in range(-5,6):
    for j in range(-3,14): box(i*.9+.008,i*.9+.892,j*.9+.008,j*.9+.892,-.06,0,conc,.008)
D=1.05; H=3.0
box(-3.4,-D,5.2,5.4,0,4.6,wall,0); box(D,3.4,5.2,5.4,0,4.6,wall,0); box(-D,D,5.2,5.4,H,4.6,wall,0)
for i in range(40):
    x=-3.4+i*.17
    if abs(x+.08)>D+.05: box(x+.01,x+.16,5.16,5.21,0,4.6,wall,.008)
for x in(-D-.1,D): box(x,x+.1,5.08,5.42,0,H+.1,rust,.015)
box(-D-1.9,D+.2,5.05,5.12,H+.08,H+.2,rust,.015); box(-D-1.75,-D-.02,5.0,5.06,.05,H+.05,teal,.015)
for z in(.9,2.0): box(-D-1.72,-D-.05,4.97,5.01,z,z+.1,rust,.01)
box(-3.4,-3.2,-3,5.4,0,4.6,wall,0); box(3.2,3.4,-3,5.4,0,4.6,wall,0); box(-3.4,3.4,-3,5.4,4.5,4.6,wall,0)
for y in(1,3): box(-3.3,3.3,y-.06,y+.06,4.2,4.5,rust,.02)
sky=box(-16,16,24,24.1,-1,16,mat('sk1','#ff8a5c',1,emit=2.1),0); sky.visible_shadow=False
q=lathe([(0,0),(1.5,0),(1.5,.05),(0,.05)],mat('sun','#ffe9c4',1,emit=7),50,loc=(.35,23.8,3.6),rot=(math.pi/2,0,0)); q.visible_shadow=False
hz=mat('hz','#8d4a4a',1); hz2=mat('hz2','#b8624f',1)
for i in range(16):
    x=-7+i*.95; h=random.uniform(.6,2.0); o=box(x,x+random.uniform(.7,1.2),21,21.5,0,h,random.choice([hz,hz2]),0); o.visible_shadow=False
for x,h in((-1.6,5.2),(2.4,4.4)): o=lathe([(.32,0),(.24,h)],hz,20,loc=(x,20.6,0)); o.visible_shadow=False
# cabides com capacetes: 11 pendurados e um gancho vazio
def helm(x,y,z,m,rz=0):
    sdf(lambda P:np.maximum(ell(P,(0,0,0),(.135,.16,.13)),-P[...,2]-.005),(-.2,-.22,-.05),(.2,.22,.17),.012,m,loc=(x,y,z),rot=(-1.15,0,rz)); lathe([(.137,0),(.165,-.004),(.167,.006),(.137,.012)],m,40,loc=(x,y,z),sy=1.17,rot=(-1.15,0,rz)); 
pos=[(sx*(1.5+c*.47),r) for sx in(-1,1) for r in range(2) for c in range(3)]
for k,(x,r) in enumerate(pos):
    y=4.75 if x<0 else 5.0; z=1.62+r*.62
    if x<0: y=4.86
    box(x-.07,x+.07,y+.02,y+.06,z+.1,z+.2,wood,.01); tube([(x,y+.02,z+.15),(x,y-.09,z+.14),(x,y-.1,z+.19)],.012,gold)
    if k!=9: helm(x,y-.09,z-.0,[yel,yel,ivory,yel,red,yel,yel,ivory,yel,None,yel,yel][k],random.uniform(-.15,.15))
for sx in(-1,1): box(min(sx*1.25,sx*2.72),max(sx*1.25,sx*2.72),4.9 if sx<0 else 5.05,4.96 if sx<0 else 5.12,1.7,1.84,wood,.015); box(min(sx*1.25,sx*2.72),max(sx*1.25,sx*2.72),4.9 if sx<0 else 5.05,4.96 if sx<0 else 5.12,2.32,2.46,wood,.015)
# armarios nas laterais
for sx in(-1,1):
    for k in range(5):
        x0,x1=sorted((sx*3.18,sx*2.6)); box(x0,x1,.9+k*.7,1.57+k*.7,0,2.1,teal if k%2 else rust,.015)
        for t in range(4): xx=sx*2.59; box(min(xx,xx-sx*.012),max(xx,xx-sx*.012),1.05+k*.7,1.42+k*.7,1.6+t*.07,1.63+t*.07,black,0)
# funcionarios saindo, de costas
for i,(x,y,m,a) in enumerate(((-.55,7.6,navy,'down'),(.1,8.6,rust,'down'),(.62,7.2,teal,'down'),(-.15,10.6,navy,'down'),(.95,11.2,rust,'down'),(-.95,10.2,teal,'down'))):
    X,Y,Z=body(x,y,m,random.uniform(.96,1.06),a,random.uniform(-.2,.2)); hair(X,Y,Z,random.choice([black,pew]))
# banco e objetos
box(-1.25,1.25,1.55,2.0,.44,.5,wood,.02)
for x in(-1.05,1.05): box(x-.05,x+.05,1.6,1.95,0,.44,rust,.012)
box(-.95,-.45,1.62,1.92,.5,.74,red,.05); tube([(-.8,1.77,.74),(-.8,1.77,.82),(-.6,1.77,.82),(-.6,1.77,.74)],.014,gold); box(-.74,-.66,1.6,1.625,.6,.66,gold,.005)
lathe([(0,0),(.065,0),(.065,.26),(.045,.3),(.05,.31),(.05,.37),(0,.38)],teal,30,loc=(-.2,1.78,.5)); lathe([(.067,.03),(.067,.05)],gold,30,loc=(-.2,1.78,.5))
for dx in(0,.17): sdf(lambda P:smin(cap(P,(0,.1,.05),(0,-.1,.05),.055),cap(P,(0,.1,.05),(0,.11,.3),.062,.07),k=.04),(-.1,-.2,-.02),(.1,.22,.4),.012,pew,loc=(.35+dx,1.75,.5))
sdf(lambda P:smin(ell(P,(0,0,.02),(.07,.09,.025)),*[cap(P,(-.045+i*.03,-.06,.02),(-.05+i*.034,-.17,.02),.016) for i in range(4)],cap(P,(.06,0,.02),(.12,-.06,.02),.018),k=.015),(-.12,-.22,-.02),(.17,.13,.07),.009,yel,loc=(.86,1.78,.5))
for i in range(5): lathe([(.05,0),(.055,.01),(.03,.02),(.03,.03)],rust,6,loc=(random.uniform(-1.6,1.6),random.uniform(.3,1.2),0))
# luz
tube([(0,2.9,4.5),(0,2.9,3.6)],.01,black); lathe([(.03,3.64),(.22,3.42),(.23,3.4),(.2,3.42)],teal,40,loc=(0,2.9,0)); lathe([(0,3.48),(.05,3.44),(0,3.38)],warmm,20,loc=(0,2.9,0)); light('POINT',(0,2.9,3.34),22,'#ffcf96',.06)
light('SUN',(0,0,0),13,'#ffab70',.012,rot=(math.radians(-77),0,math.radians(-3))); 
h=aim(light('SPOT',(1.2,2.6,3.9),260,'#ffe0b8'),(1.97,5.0,2.3)); h.data.spot_size=.45; h.data.spot_blend=.9
h=aim(light('SPOT',(-1.2,2.4,3.9),230,'#bfeef5'),(-1.97,4.8,2.0)); h.data.spot_size=.6; h.data.spot_blend=.9
light('AREA',(0,-1.8,3.6),150,'#3fc2d6',3,rot=(math.radians(48),0,0)); light('AREA',(-2.3,2.5,4.1),110,'#2fa9c4',2,rot=(0,-.4,0)); light('AREA',(2.3,2.5,4.1),110,'#2fa9c4',2,rot=(0,.4,0))
fog((-3.15,-2.8,0),(3.15,5.1,4.4),.011,'#e8e0dc',.45)
camera((0,-1.9,1.85),(0,4,1.45),54,960,1560)
render(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]))

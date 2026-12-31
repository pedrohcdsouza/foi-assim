import sys; from lib import *
reset(); from common import *
world('#17505e',.12)
wall=mat('wa','#1f5f6b',.85,bump=.3,scale=4,var=.25); velv=mat('ve','#7d2234',.8,bump=.2,scale=40,var=.25); white=mat('wh','#e9e4dc',.85); green=mat('gr','#3f7a5c',.7); purple=mat('pu','#4b2a55',.75)
# piso em taco
fl=[mat('f%d'%i,c,.25,var=.2,scale=6,coat=.3) for i,c in enumerate(['#5b3222','#6d3d28','#4a281c'])]
for i in range(-14,14):
    for j in range(-6,26):
        a=(i+j)%2; box(i*.3+.003,i*.3+.297,j*.3+.003,j*.3+.297,-.04,0,fl[(i*3+j*7)%3],.003)
box(-4.2,4.2,-2,8,-.2,-.05,black,0)
box(-4,4,7.0,7.2,0,5,wall,0); box(-3.7,-3.5,-2,7.2,0,5,wall,0); box(3.5,3.7,-2,7.2,0,5,wall,0); box(-4,4,-2,7.2,4.6,4.8,wall,0)
for z in(0,.95): box(-3.6,3.6,6.92,7.0,z,z+.12,wood,.02)
# janela com por do sol + cortinas
sk=mat('sky','#ff8a5c',1,emit=2.6); box(-1.15,1.15,6.93,6.98,1.3,3.7,sk,0)
for x in(-1.15,-.02,1.11): box(x,x+.05,6.86,6.94,1.3,3.7,pew,.008)
for z in(1.27,2.45,3.65): box(-1.2,1.2,6.86,6.94,z,z+.06,pew,.008)
curtain(-2.0,-.95,6.75,.9,4.0,velv,14,.07); curtain(.95,2.0,6.75,.9,4.0,velv,14,.07); tube([(-2.2,6.75,4.02),(2.2,6.75,4.02)],.035,gold)
# globo espelhado
mir=mat('mi','#ffffff',.04,1); V=[];F=[]
for i in range(14):
    t0=math.pi*i/14+.012;t1=math.pi*(i+1)/14-.012; n=max(4,int(26*math.sin((t0+t1)/2)))
    for j in range(n):
        p0=2*math.pi*j/n+.015;p1=2*math.pi*(j+1)/n-.015;b=len(V)
        for t,p in((t0,p0),(t1,p0),(t1,p1),(t0,p1)): V.append((.36*math.sin(t)*math.cos(p),.36*math.sin(t)*math.sin(p),.36*math.cos(t)))
        F.append((b,b+1,b+2,b+3))
obj('globo',V,F,mir,False,loc=(0,3.9,3.42)); sdf(lambda P:np.linalg.norm(P,axis=-1)-.35,(-.4,-.4,-.4),(.4,.4,.4),.04,black,loc=(0,3.9,3.42)); tube([(0,3.9,3.78),(0,3.9,4.6)],.008,steel)
# bandeirinhas
cols=[coral,ivory,teal,gold,ox]
for (x0,x1,y,z) in((-3.4,3.4,5.6,3.75),(-3.4,3.4,4.4,4.05)):
    P=[(x0+(x1-x0)*t,y,z-.55*(1-(2*t-1)**2)) for t in np.linspace(0,1,40)]; tube(P,.006,ivory)
    for k in range(1,39,2):
        x,yy,zz=P[k]; obj('b',[(x-.09,yy,zz),(x+.09,yy,zz),(x,yy+.01,zz-.22)],[(0,1,2)],cols[k%5],False)
# convidados fantasiados em pe, de costas ou de lado, aplaudindo
def body(x,y,m,h=1,arms='clap',yaw=0,skirt=False):
    def f(P):
        P=P/h
        t=smin(ell(P,(0,0,1.2),(.2,.13,.27)),ell(P,(0,0,.93),(.17,.13,.15)),cap(P,(-.17,0,1.38),(.17,0,1.38),.07),cap(P,(0,0,1.4),(0,0,1.52),.05),k=.09)
        l=smin(cap(P,(-.09,0,.9),(-.11,.02,.1),.09,.055),cap(P,(.09,0,.9),(.11,-.03,.1),.09,.055),k=.02)
        s=[]
        for q in(-1,1):
            if arms=='clap': e,w=(q*.31,.1,1.12),(q*.05,.32,1.36)
            elif arms=='up': e,w=(q*.36,.0,1.55),(q*.3,.03,1.86)
            else: e,w=(q*.3,-.02,1.12),(q*.27,.1,.88)
            s.append(smin(cap(P,(q*.21,0,1.37),e,.062,.05),cap(P,e,w,.05,.038),k=.03))
        return smin(t,l,*s,k=.045)*h
    sdf(f,(-.5,-.3,-.02),(.5,.5,2.0*h),.02,m,loc=(x,y,0),rot=(0,0,yaw))
    if skirt: lathe([(.46,.12),(.4,.3),(.3,.65),(.18,1.0)],m,60,lambda a,z:.1*math.sin(11*a)*(1-z),loc=(x,y,0))
    sdf(lambda P:ell(P,(0,0,0),(.095,.11,.125)),(-.15,-.16,-.16),(.15,.18,.16),.014,skin,loc=(x,y,1.64*h),rot=(0,0,yaw))
    return x,y,1.64*h
def hair(x,y,z,m): sdf(lambda P:smin(ell(P,(0,-.02,.03),(.108,.122,.118)),ell(P,(0,-.08,-.12),(.085,.05,.14)),k=.04),(-.2,-.2,-.3),(.2,.15,.2),.014,m,loc=(x,y,z))
Y=4.1
# bruxa
x,y,z=body(-1.05,Y,black,.97,'clap',-.35,True); hair(x,y,z,mat('ru','#a8452b',.6)); lathe([(0,.62),(.03,.5),(.075,.3),(.115,.1),(.12,.085),(.3,.06),(.31,.05),(0,.05)],purple,40,lambda a,q:.05*math.sin(3*a+q*8),loc=(x,y,z),rot=(-.12,.14,0)); lathe([(.121,.09),(.112,.135)],gold,40,loc=(x,y,z),rot=(-.12,.14,0))
# diabo
x,y,z=body(1.05,Y+.05,ox,1.03,'clap',.35); hair(x,y,z,black)
for q in(-1,1): tube([(x+q*(.05+.05*math.sin(t*2)),y,z+.1+.16*t) for t in np.linspace(0,1,8)],.02,ox)
tube([(x+.02,y-.12,.95),(x+.12,y-.3,.7),(x+.3,y-.32,.62),(x+.4,y-.3,.85)],.018,ox); obj('tail',[(x+.4,y-.3,1.0),(x+.33,y-.3,.83),(x+.47,y-.3,.83)],[(0,1,2)],ox,False)
# fantasma de lencol
lathe([(.42,.03),(.36,.4),(.3,.8),(.26,1.15),(.2,1.4),(.14,1.56),(.125,1.68),(.09,1.78),(0,1.82)],white,120,lambda a,q:.1*math.sin(9*a+q)*max(0,1-q/1.4),loc=(-1.95,Y+.7,0))
# rei
x,y,z=body(1.95,Y+.8,purple,1.05,'up',.3); hair(x,y,z,mat('h3','#b9a893',.6)); lathe([(.112,.1),(.13,.2)],gold,40,lambda a,q:0,loc=(x,y,z))
for k in range(8): a=k*math.pi/4; lathe([(.028,0),(0,.09)],gold,10,loc=(x+.128*math.cos(a),y+.128*math.sin(a),z+.19))
# coelho e pirata ao fundo
x,y,z=body(-.62,Y+1.35,ivory,.95,'up',-.1); 
for q in(-1,1): sdf(lambda P:ell(P,(0,0,0),(.04,.025,.17)),(-.07,-.05,-.2),(.07,.05,.2),.014,ivory,loc=(x+q*.05,y,z+.25),rot=(0,q*.2,0))
x,y,z=body(.68,Y+1.4,navy,1.0,'up',.1); hair(x,y,z,black); lathe([(0,.2),(.1,.17),(.12,.08),(.27,.16),(.28,.15),(.12,.05)],black,40,loc=(x,y,z),sy=.6)
# sofa visto de tras, com o vencedor sentado (so nuca e braco)
SY=2.75
def rb(x0,x1,y0,y1,z0,z1,m): box(x0,x1,y0,y1,z0,z1,m,.07)
rb(-.95,.95,SY,SY+.24,.12,.93,velv); rb(-1.12,-.86,SY,SY+.95,.12,.7,velv); rb(.86,1.12,SY,SY+.95,.12,.7,velv); rb(-.9,.9,SY+.2,SY+.95,.15,.46,velv)
for i in range(9):
    for j in range(2): lathe([(0,.0),(.018,.004),(.022,.012)],gold,14,loc=(-.8+i*.2,SY-.012,.4+j*.27),rot=(math.pi/2,0,0))
tube([(-.95,SY-.01,.945),(.95,SY-.01,.945)],.018,gold)
for x in(-.98,.98): lathe([(.03,0),(.05,.06),(.035,.12)],gold,16,loc=(x,SY+.1,0))
hx,hy,hz=.12,SY+.38,1.10
sdf(lambda P:smin(ell(P,(0,0,-.3),(.23,.14,.24)),cap(P,(0,0,-.16),(.02,0,-.03),.055),k=.08),(-.35,-.25,-.6),(.35,.25,.05),.016,mat('jk','#33434a',.8,bump=.4,scale=30,var=.4),loc=(hx,hy,hz-.02))
sdf(lambda P:ell(P,(0,0,0),(.095,.11,.125)),(-.15,-.16,-.16),(.15,.18,.16),.012,skin,loc=(hx+.05,hy,hz+.06),rot=(.1,.35,0)); sdf(lambda P:smin(ell(P,(0,-.03,.03),(.108,.115,.115)),k=.02),(-.15,-.2,-.12),(.15,.15,.18),.012,black,loc=(hx+.05,hy,hz+.07),rot=(.1,.35,0))
# --- mesa e trofeu em primeiro plano
TY=1.3
lathe([(.0,.0),(.36,.0),(.38,.03),(.3,.07),(.09,.13),(.07,.5),(.12,.6),(.52,.64),(.54,.68),(0,.68)],wood,60,loc=(0,TY,0))
Z=.68; box(-.15,.15,TY-.15,TY+.15,Z,Z+.05,black,.012); box(-.115,.115,TY-.115,TY+.115,Z+.05,Z+.15,black,.012); box(-.075,.075,TY-.122,TY-.115,Z+.075,Z+.125,gold,.003)
lathe([(.0,.15),(.1,.15),(.105,.165),(.05,.19),(.028,.23),(.045,.26),(.028,.29),(.05,.33),(.13,.4),(.175,.5),(.19,.64),(.2,.66),(.185,.66),(.165,.5),(.1,.4),(0,.37)],gold,70,lambda a,q:.035*math.cos(16*a) if .38<q<.52 else 0,loc=(0,TY,Z))
for q in(-1,1): tube([(q*(.17+.13*math.sin(t)),TY,Z+.6-.24*(1-math.cos(t))/2-.02) for t in np.linspace(.1,math.pi,24)],.014,gold)
# confete, serpentina, copos
cf=[obj('cf',[(0,0,0),(.022,0,.002),(.022,.014,.003),(0,.014,0)],[(0,1,2,3)],m,False,loc=(0,-50,0)) for m in cols+[ivory,gold]]
for i in range(520): inst(random.choice(cf),(random.uniform(-2.4,2.4),random.uniform(-.2,5),.004),(0,0,random.uniform(0,6)),random.uniform(.8,1.8))
for i in range(260): inst(random.choice(cf),(random.uniform(-2,2),random.uniform(1.0,5),random.uniform(.6,3.6)),tuple(random.uniform(0,6) for _ in range(3)),random.uniform(.7,1.5))
for i in range(40): r=random.uniform(.17,.48);a=random.uniform(0,6.3); inst(random.choice(cf),(r*math.cos(a),TY+r*math.sin(a),Z+.004),(0,0,random.uniform(0,6)),random.uniform(.8,1.5))
for (a,b,m) in((-.6,.5,coral),(.75,.3,teal),(-.9,1.8,gold)): tube([(a+.1*math.cos(t*2.6)+t*.12,b+.1*math.sin(t*2.6),.02+.01*math.sin(t)) for t in np.linspace(0,14,140)],.006,m)
for x,y,m in((-.36,TY+.1,coral),(.38,TY-.02,teal)): lathe([(0,0),(.035,0),(.048,.11),(.045,.11),(.032,.01),(0,.01)],m,24,loc=(x,y,Z))
for q,(x,y,h) in enumerate(((-.95,.75,.2),(-.75,.5,.13),(-1.1,.45,.26),(.95,.7,.24),(.78,.45,.15),(1.12,.4,.2))): candle(x,y,0,h,.03,L=.5)
# luz
light('AREA',(0,6.6,2.5),190,'#ff8f60',2.0,rot=(-math.pi/2,0,0),sy=2.2)
s1=aim(light('SPOT',(-1.6,-.3,3.6),520,'#ffd9b0'),(0,TY,1.05)); s1.data.spot_size=.42; s1.data.spot_blend=.8
s2=aim(light('SPOT',(2.6,2.2,4.3),1100,'#3fc2d6'),(0,3.9,3.42)); s2.data.spot_size=.35
s3=aim(light('SPOT',(-2.6,2.0,4.3),1100,'#ff7a66'),(0,3.9,3.42)); s3.data.spot_size=.35
light('AREA',(-2.4,1.5,4.3),300,'#2fa9c4',2,rot=(0,-.4,0)); light('AREA',(2.4,1.5,4.3),300,'#2fa9c4',2,rot=(0,.4,0)); light('AREA',(0,-1.6,3),110,'#6fd0de',2,rot=(math.radians(50),0,0))
for i in range(90):
    a=random.uniform(0,6.3); 
fog((-3.5,-1.9,0),(3.5,6.9,4.6),.007,'#e8e0dc',.45)
camera((0,-1.75,2.25),(0,4,1.42),53,960,1560)
render(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]))

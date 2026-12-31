import sys; from lib import *
reset(); world('#1f6070',.12)
plaster=mat('pl','#3f7f86',.9,bump=.5,scale=6,var=.35); stone=mat('st','#5d8f92',.8,bump=.4,scale=14,var=.25)
wood=mat('wd','#5a1f1c',.22,bump=.08,scale=9,var=.4,coat=.6); pew=mat('pw','#4a2a1e',.45,bump=.2,scale=12,var=.4)
gold=mat('gd','#d99a55',.25,1); black=mat('bk','#120f18',.75); navy=mat('nv','#13283a',.7,bump=.1,scale=60); skin=mat('sk','#c98363',.5,sss=.2)
wax=mat('wx','#fbe8cf',.5,sss=.4); steel=mat('sl','#dfe8ea',.15,1); flame=mat('fl','#ff9a3c',1,emit=26)
ivory=mat('iv','#fff0dc',.6,sss=.3); coral=mat('co','#f0705a',.6,sss=.3); ox=mat('ox','#8e2333',.6,sss=.2); leaf=mat('lf','#1f5a4a',.5)
cloth=[mat('c%d'%i,c,.85) for i,c in enumerate(['#17212b','#2a1a26','#10262c','#33202a'])]
# floor tiles
tA=mat('tA','#e8d2b4',.22,var=.2,scale=5);tB=mat('tB','#15424c',.22,var=.3,scale=5);tC=mat('tC','#9c3d3a',.22,var=.2,scale=5)
s=.42
for i in range(-9,9):
    for j in range(-4,27):
        x,y=i*s,j*s; m=tA if (i+j)%2 else tB
        box(x+.004,x+s-.004,y+.004,y+s-.004,-.05,0,m,.004)
        if not(i+j)%2: prism([(x+s/2,y+.09),(x+s-.09,y+s/2),(x+s/2,y+s-.09),(x+.09,y+s/2)],-.01,.002,tC,0)
box(-5,5,-3,12,-.2,-.06,stone,0)
# end wall with arch
W,H=1.3,3.1; YD=10.4
arch=[(-W,0)]+[(-W*math.cos(a)*1, H+1.75*math.sin(a)**.92) for a in np.linspace(0,math.pi,41)]+[(W,0)]
def wallarch(ar,x1,z1,y0,y1,m):
    n=len(ar); out=[]
    for x,z in ar:
        t=min((x1/abs(x)) if abs(x)>1e-6 else 1e9,1e9); out.append((max(-x1,min(x1,x*2.6)),0 if z==0 else z1 if abs(x)<W*.93 else z))
    v=[(x,y,z) for y in(y0,y1) for x,z in ar]+[(x,y,z) for y in(y0,y1) for x,z in out]; f=[]
    for i in range(n-1):
        f+= [(i,i+1,2*n+i+1,2*n+i),(i,n+i,n+i+1,i+1)]
    obj('w',v,f,m,False)
wallarch(arch,3.6,8,YD,YD+.7,plaster)
box(1.3*2.6,5,YD,YD+.7,0,8,plaster,0); box(-5,-1.3*2.6,YD,YD+.7,0,8,plaster,0)
def tube(pts,r,m,seg=10,close=False):
    c=bpy.data.curves.new('t','CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=4; sp=c.splines.new('POLY'); sp.points.add(len(pts)-1)
    for p,q in zip(sp.points,pts): p.co=(*q,1)
    sp.use_cyclic_u=close; c.materials.append(m); o=bpy.data.objects.new('t',c); bpy.context.collection.objects.link(o); return o
for d,r in((.0,.07),(.16,.045),(.28,.06)):
    k=1+d/W; tube([(x*k,YD-.02-d*.1,z*(1+d/5)) for x,z in arch],r,stone)
# doors open
for sg in(-1,1):
    for q in range(4): box(sg*W-.03,sg*W+.03,YD+.75+q*.27,YD+1.0+q*.27,.02,3.2,pew,.01)
# side walls, columns, ribs
for sg in(-1,1):
    box(min(sg*3.3,sg*3.7),max(sg*3.3,sg*3.7),-3,YD,0,8,plaster,0)
    for y in(2.6,5.2,7.8):
        lathe([(.34,0),(.34,.25),(.27,.3),(.29,.38),(.22,.45),(.2,3.3),(.26,3.4),(.24,3.48),(.36,3.7),(.36,3.85)],stone,40,loc=(sg*2.75,y,0),fold=lambda a,z:.05*math.cos(12*a) if .5<z<3.3 else 0)
        tube([(sg*2.75*math.cos(a),y,3.8+2.5*math.sin(a)) for a in np.linspace(0,math.pi/2,20)],.12,stone)
    for y in(3.9,6.5,9.1):  # niches with saints
        lathe([(0.0,2.0),(.2,2.0),(.17,2.35),(.12,2.7),(.13,2.85),(.05,2.95),(.075,3.05),(.06,3.17),(0,3.2)],gold,24,loc=(sg*3.05,y,0),fold=lambda a,z:.12*math.sin(9*a) if z<2.7 else 0)
        tube([(sg*3.05+.17*math.cos(a),y,3.12+.17*math.sin(a)) for a in np.linspace(0,6.28,24)],.012,gold)
        box(sg*3.15-.2,sg*3.15+.2,y-.22,y+.22,1.88,2.0,stone,.02)
box(-3.7,3.7,-3,YD,6.4,6.6,plaster,0)
# pews + mourners
def person(x,y,z,m,tilt=0,hat=0,yaw=0,arm=0,hair=black):
    def f(P):
        d=smin(ell(P,(0,0,.25),(.2,.14,.34)),cap(P,(-.17,0,.44),(.17,0,.44),.075),cap(P,(0,0,.5),(tilt*.3,0,.68),.05),k=.08)
        if arm: d=smin(d,cap(P,(.2,0,.42),(.24,.14,.22),.055),cap(P,(.24,.14,.22),(.06+tilt*.3,.13,.62),.045,.035),k=.04)
        else: d=smin(d,cap(P,(-.21,0,.42),(-.25,.08,.12),.055),cap(P,(.21,0,.42),(.25,.08,.12),.055),k=.04)
        return d
    sdf(f,(-.45,-.3,-.15),(.45,.35,.8),.022,m,loc=(x,y,z),rot=(0,0,yaw))
    c,sn=math.cos(yaw),math.sin(yaw); hx=x+c*tilt*.35; hy=y+sn*tilt*.35
    sdf(lambda P:smin(ell(P,(0,0,0),(.088,.105,.12)),ell(P,(0,.1,-.01),(.02,.03,.03)),k=.03),(-.15,-.16,-.16),(.15,.18,.16),.012,skin,loc=(hx,hy,z+.79),rot=(0,tilt,yaw))
    sdf(lambda P:smin(ell(P,(0,-.02,.03),(.1,.115,.115)),ell(P,(0,-.11,.0),(.06,.06,.06)),k=.03),(-.15,-.2,-.05),(.15,.12,.2),.012,hair,loc=(hx,hy,z+.8),rot=(-.15,tilt,yaw))
    if hat: lathe([(.0,.2),(.1,.19),(.115,.09),(.24,.07),(.25,.06),(0,.05)],m,30,loc=(hx,hy,z+.8),rot=(0,tilt+.12,yaw))
hairs=[black,mat('h2','#5b2f1e',.6),mat('h3','#b9a893',.6)]
for r,y in enumerate((4.3,5.6,6.9,8.2)):
    for sg in(-1,1):
        xa,xb=sorted((sg*1.18,sg*2.6))
        box(xa,xb,y-.03,y+.03,.3,.95,pew,.015); box(xa-.01,xb+.01,y-.05,y+.05,.95,1.02,pew,.02); box(xa,xb,y+.03,y+.45,.42,.47,pew,.01)
        prism([(y-.09,0),(y+.48,0),(y+.48,.5),(y+.2,.6),(y+.07,1.08),(y-.09,1.08)],-.035,.035,pew,.015,loc=(sg*1.18,0,0),rot=(math.pi/2,0,math.pi/2))
        for q,xx in enumerate((1.5,1.95,2.35)):
            if random.random()<.86:
                yw=random.uniform(-.3,.3)+(sg*.75 if q==0 else sg*.4)
                person(sg*xx,y+.24,.55+random.uniform(-.03,.25 if q else .3),random.choice(cloth),random.uniform(-.2,.2),random.random()<.35,yw,random.random()<.45,random.choice(hairs))
# --- widow (seen from behind, facing +y)
FY=4.95
fold=lambda a,z:(.10*math.sin(13*a+2*z)+.05*math.sin(29*a))*max(0,1-z/1.0)
ln=lathe([(.50,.0),(.47,.03),(.40,.25),(.33,.5),(.27,.75),(.2,.93),(.155,1.04),(.17,1.16),(.2,1.28),(.19,1.36),(.1,1.43),(.055,1.47),(.05,1.55)],black,140,fold,loc=(0,FY,0),sy=.85)
# train
lathe([(.5,.0),(.42,.05),(.2,.12),(0,.16)],black,90,lambda a,z:.12*math.sin(11*a),loc=(0,FY-.42,0),sx=.8,sy=1.25)
sdf(lambda P:np.minimum(smin(cap(P,(-.18,0,1.33),(-.29,-.1,1.08),.055,.045),cap(P,(-.29,-.1,1.08),(-.055,-.235,.97),.043,.03),k=.03),smin(cap(P,(.18,0,1.33),(.29,-.1,1.08),.055,.045),cap(P,(.29,-.1,1.08),(.055,-.235,.97),.043,.03),k=.03)),(-.4,-.32,.85),(.4,.12,1.45),.011,black,loc=(0,FY,0))
for sg in(-1,1):
    sdf(lambda P:smin(ell(P,(sg*.03,-.25,.945),(.035,.028,.045)),*[cap(P,(sg*(.015+i*.014),-.26,.93),(sg*(-.005+i*.016),-.27,.865+.006*i),.0095) for i in range(4)],k=.012),(-.1,-.32,.83),(.1,-.2,1.0),.006,skin,loc=(0,FY,0))
    for dz in(0,.018): tube([(sg*.07+.043*math.cos(a),FY-.225+.043*math.sin(a),.985+dz+.012*math.cos(a)*sg) for a in np.linspace(0,6.1,24)],.008,steel,close=True)
for i in range(4): tube([(-.027+i*.018+.013*math.cos(a),FY-.268+(.006*math.sin(a) if i%2 else 0),.985+(.008)*math.sin(a)) for a in np.linspace(0,6.1,12)],.004,steel,close=True)
# head turned to the side with bun
sdf(lambda P:smin(ell(P,(0,0,0),(.085,.1,.118)),ell(P,(0,.1,-.012),(.016,.028,.022)),ell(P,(0,.075,-.075),(.035,.035,.03)),k=.025),(-.15,-.15,-.16),(.15,.17,.16),.009,skin,loc=(0,FY,1.62),rot=(.12,0,1.9))
sdf(lambda P:smin(ell(P,(0,-.025,.025),(.096,.11,.113)),ell(P,(0,-.13,.0),(.06,.055,.06)),k=.02),(-.15,-.22,-.12),(.15,.12,.18),.01,black,loc=(0,FY,1.625),rot=(.12,0,1.9))
# lace veil
lace=bpy.data.materials.new('lace'); lace.use_nodes=True; N=lace.node_tree.nodes;L=lace.node_tree.links; b=N['Principled BSDF']; b.inputs['Base Color'].default_value=hexc('#1a1420'); b.inputs['Roughness'].default_value=.7
tc=N.new('ShaderNodeTexCoord'); vo=N.new('ShaderNodeTexVoronoi'); vo.feature='DISTANCE_TO_EDGE'; vo.inputs['Scale'].default_value=26
mth=N.new('ShaderNodeMath'); mth.operation='LESS_THAN'; mth.inputs[1].default_value=.085; mx=N.new('ShaderNodeMath'); mx.operation='MAXIMUM'; mx.inputs[1].default_value=.45
L.new(tc.outputs['Object'],vo.inputs['Vector']); L.new(vo.outputs['Distance'],mth.inputs[0]); L.new(mth.outputs[0],mx.inputs[0]); L.new(mx.outputs[0],b.inputs['Alpha'])
lathe([(0,1.80),(.06,1.79),(.1,1.755),(.125,1.69),(.14,1.6),(.17,1.48),(.24,1.34),(.29,1.2),(.32,1.08)],lace,160,lambda a,z:.09*math.sin(12*a)*max(0,min(1,(1.65-z)/.4)),loc=(0,FY,0),sy=.95)
sdf(lambda P:np.minimum.reduce([ell(P,(x,-.02,1.79+.02*math.cos(x*20)),(.022,.02,.04)) for x in(-.08,-.04,0,.04,.08)]),(-.13,-.08,1.7),(.13,.06,1.87),.007,gold,loc=(0,FY,0))
# --- officers
def officer(x,sg,y):
    # sg: direction towards widow
    def body(P):
        t=smin(ell(P,(0,0,1.22),(.215,.13,.25)),ell(P,(0,0,.95),(.175,.125,.14)),cap(P,(-.19,0,1.4),(.19,0,1.4),.07),cap(P,(0,0,1.42),(0,0,1.53),.055),k=.09)
        l=smin(cap(P,(-.09,0,.92),(-.1,.13,.5),.095,.07),cap(P,(-.1,.13,.5),(-.1,.12,.1),.068,.055),k=.04)
        r=smin(cap(P,(.09,0,.92),(.1,.02,.5),.095,.07),cap(P,(.1,.02,.5),(.1,-.28,.16),.068,.055),k=.04)
        a=smin(cap(P,(sg*.24,0,1.38),(sg*.33,-.05,1.12),.068,.055),cap(P,(sg*.33,-.05,1.12),(sg*.5,.0,1.13),.052,.038),k=.04)
        o=smin(cap(P,(-sg*.24,0,1.38),(-sg*.33,-.06,1.1),.068,.055),cap(P,(-sg*.33,-.06,1.1),(-sg*.33,.08,.88),.052,.038),k=.04)
        return smin(t,l,r,a,o,k=.045)
    sdf(body,(-.62,-.42,.0),(.62,.32,1.62),.016,navy,loc=(x,y,0))
    sdf(lambda P:smin(cap(P,(-.1,.1,.06),(-.1,.24,.045),.055),cap(P,(-.1,.12,.05),(-.1,.12,.3),.066),k=.03),(-.2,0,-.02),(0,.34,.4),.014,black,loc=(x,y,0))
    sdf(lambda P:smin(cap(P,(.1,-.33,.1),(.1,-.24,.03),.05),cap(P,(.1,-.29,.14),(.1,-.18,.32),.066),k=.03),(-.0,-.45,-.03),(.2,-.05,.42),.014,black,loc=(x,y,0))
    sdf(lambda P:np.minimum(ell(P,(sg*.53,.0,1.13),(.05,.04,.04)),ell(P,(-sg*.33,.1,.84),(.04,.045,.055))),(-.62,-.1,.75),(.62,.2,1.2),.012,skin,loc=(x,y,0))
    sdf(lambda P:smin(ell(P,(0,0,0),(.09,.105,.12)),ell(P,(-.095,0,0),(.016,.028,.035)),ell(P,(.095,0,0),(.016,.028,.035)),ell(P,(0,.1,-.01),(.018,.028,.025)),k=.02),(-.16,-.16,-.16),(.16,.18,.16),.01,skin,loc=(x,y,1.63),rot=(0,0,-sg*.5))
    sdf(lambda P:ell(P,(0,-.02,.0),(.097,.107,.085)),(-.15,-.16,-.07),(.15,.14,.1),.01,black,loc=(x,y,1.64))
    lathe([(.108,.045),(.112,.1),(.165,.15),(.168,.17),(.1,.19),(0,.195)],navy,40,loc=(x,y,1.63),sy=1.05,rot=(.06,0,0)); lathe([(.114,.05),(.116,.075)],gold,40,loc=(x,y,1.63),sy=1.05,rot=(.06,0,0))
    lathe([(.188,.93),(.19,.985)],black,40,loc=(x,y,0),sy=.72)
    box(x-.03,x+.03,y-.145,y-.13,.935,.98,gold,.004)
    for q in(-1,1): box(x+q*.19-.05,x+q*.19+.05,y-.05,y+.05,1.455,1.475,gold,.006)
    tube([(x-sg*.2,y-.1,.93),(x-sg*.23,y-.13,.55)],.018,black)
    box(x+sg*.16-.03,x+sg*.16+.03,y-.15,y-.08,.8,.95,black,.01)
officer(-.78,1,FY+.05); officer(.78,-1,FY+.12)
# --- coffin
def hexa(k,y0=0): return [(-.2*k,.0+y0-(k-1)*.3),(.2*k,.0+y0-(k-1)*.3),(.40*k,1.45),(.27*k,2.05+(k-1)*.3),(-.27*k,2.05+(k-1)*.3),(-.40*k,1.45)]
CY=1.35; CZ=.42
prism(hexa(1.06),CZ,CZ+.05,wood,.02,loc=(0,CY,0)); prism(hexa(1.0),CZ+.05,CZ+.36,wood,.015,loc=(0,CY,0)); prism(hexa(1.09),CZ+.36,CZ+.40,wood,.018,loc=(0,CY,0)); prism(hexa(1.0),CZ+.40,CZ+.46,wood,.03,loc=(0,CY,0)); prism(hexa(.78,.12),CZ+.46,CZ+.5,wood,.02,loc=(0,CY,0))
for z in(CZ+.1,CZ+.33): tube([(x*1.005,CY+y,z) for x,y in hexa(1.0)],.007,gold,close=True)
for sg in(-1,1):
    for t in(.25,.6,.88):
        x=sg*(.2+(.2)*t+.02); y=CY+1.45*t; tube([(x+.045*sg*math.sin(a),y-.11*math.cos(a),CZ+.24-.05*math.sin(a)) for a in np.linspace(0,math.pi,16)],.011,gold)
tube([(-.09,CY-.03,CZ+.25),(-.07,CY-.07,CZ+.2),(.07,CY-.07,CZ+.2),(.09,CY-.03,CZ+.25)],.011,gold)
for x,y in((-.2,.25),(.2,.25),(-.28,1.75),(.28,1.75)): lathe([(.07,0),(.075,.03),(.035,.06),(.05,.12),(.028,.2),(.045,.3),(.03,.36),(.06,CZ)],gold,24,loc=(x,CY+y,0))
# crucifix-free brass plate
box(-.07,.07,CY+.22,CY+.3,CZ+.5,CZ+.506,gold,.004)
# flowers
def rose(m):
    V=[];F=[]
    for i in range(22):
        a=i*2.4; t=i/21; r=.012+.055*t; w=.03+.05*t; h=.075-.03*t; op=.15+1.0*t; b=len(V)
        for u in range(6):
            for v in range(5):
                uu=(u/5-.5)*2; vv=v/4; rr=r*.4+vv*h*math.sin(op)+.008*vv*vv*(1-uu*uu); ang=a+uu*w/(r+.02)*.8*math.sin(math.pi*(.25+.6*vv))
                V.append((rr*math.cos(ang),rr*math.sin(ang),.0+vv*h*math.cos(op*.8)-.012*t+.006*math.sin(uu*4+i)))
        for u in range(5):
            for v in range(4): F.append((b+u*5+v,b+(u+1)*5+v,b+(u+1)*5+v+1,b+u*5+v+1))
    o=obj('rose',V,F,m,True,loc=(0,-50,0)); return o
def lily():
    V=[];F=[]
    for p in range(6):
        a0=p*math.pi/3; b=len(V)
        for i in range(9):
            t=i/8; r=.01+.12*t**1.2; z=.12*math.sin(t*2.3); w=.034*math.sin(math.pi*min(1,t*.93+.05))**.8
            for q in(-1,0,1): V.append((r*math.cos(a0)-q*w*math.sin(a0),r*math.sin(a0)+q*w*math.cos(a0),z+(.010 if q else 0)))
        for i in range(8):
            for q in(0,1): F.append((b+i*3+q,b+i*3+q+1,b+(i+1)*3+q+1,b+(i+1)*3+q))
    return obj('lily',V,F,ivory,True,loc=(0,-50,0))
R=[rose(coral),rose(ox),rose(ivory),rose(coral)]; LY=lily()
lf=obj('leaf',[(0,0,0),(.03,.05,.012),(0,.06,0),(-.03,.05,.012),(.02,.11,.01),(0,.16,-.02),(-.02,.11,.01)],[(0,1,2),(0,2,3),(2,1,4),(2,4,5),(2,5,6),(2,6,3)],leaf,loc=(0,-50,0))
for i in range(150):
    t=random.gauss(1.05,.42); t=max(.4,min(1.95,t)); hw=(.2+.2*min(t,1.45)/1.45)*.92; x=random.gauss(0,.5)*hw; x=max(-hw*1.15,min(hw*1.15,x))
    dome=.12*math.exp(-(x/hw)**2*1.3)*math.exp(-((t-1.05)/.55)**2); z=CZ+.49+dome*random.uniform(.75,1.05)-(.06 if abs(x)>hw*.95 else 0)
    n=(random.uniform(-.4,.2),x/hw*.8+random.uniform(-.2,.2),random.uniform(0,6.3)); k=random.random()
    if k<.24: inst(LY,(x,CY+t,z+.02),n,random.uniform(.9,1.25))
    elif k<.78: inst(random.choice(R),(x,CY+t,z),n,random.uniform(.85,1.35))
    for _ in range(2): inst(lf,(x+random.uniform(-.05,.05),CY+t+random.uniform(-.05,.05),z-.015),(random.uniform(-.2,.6),random.uniform(-.4,.4),random.uniform(0,6.3)),random.uniform(.9,1.4))
pet=[obj('pt',[(0,0,0),(.03,.015,.012),(.035,.045,.015),(0,.06,.006),(-.035,.045,.015),(-.03,.015,.012),(0,.03,0)],[(6,i,(i+1)%6) for i in range(6)],m,loc=(0,-50,0)) for m in(coral,ox,ivory)]
for i in range(130): inst(random.choice(pet),(random.gauss(0,.6),random.uniform(.6,5.5),.006),(0,0,random.uniform(0,6.3)),random.uniform(.7,1.3))
# --- candles
fp=[(0,0),(.012,.012),(.0155,.028),(.011,.055),(.004,.08),(0,.092)]
def candle(x,y,z,h,r=.022,L=0):
    lathe([(0,h-.004),(r*.7,h-.006),(r,h),(r*1.03,h-.02),(r,h-.05),(r,0)],wax,24,lambda a,q:.1*math.sin(5*a+x*9) if q>h*.5 else 0,loc=(x,y,z))
    for q in range(3):
        a=random.uniform(0,6.3); hh=random.uniform(.25,.7)*h; tube([(x+r*math.cos(a),y+r*math.sin(a),z+h-.005),(x+r*1.1*math.cos(a),y+r*1.1*math.sin(a),z+h-hh)],.005,wax)
    lathe(fp,flame,14,loc=(x,y,z+h+.008),rot=(random.uniform(-.1,.1),random.uniform(-.1,.1),0))
    if L: light('POINT',(x,y,z+h+.05),L,'#ff9d4d',.03)
def candelabra(x,y,hh):
    lathe([(.17,0),(.18,.03),(.1,.07),(.035,.13),(.03,.3),(.055,.35),(.025,.4),(.02,hh*.6),(.05,hh*.63),(.02,hh*.67),(.018,hh),(.06,hh+.02),(.06,hh+.035)],gold,28,loc=(x,y,0))
    candle(x,y,hh+.03,.26,L=1.5)
    for i in range(4):
        a=i*math.pi/2+.5; c,s_=math.cos(a),math.sin(a)
        tube([(x+c*r,y+s_*r,z) for r,z in((.02,hh*.75),(.08,hh*.7),(.15,hh*.72),(.19,hh*.8),(.19,hh*.88))],.01,gold)
        lathe([(0,0),(.045,.01),(.05,.03)],gold,20,loc=(x+c*.19,y+s_*.19,hh*.87)); candle(x+c*.19,y+s_*.19,hh*.89,random.uniform(.12,.24),L=.5)
candelabra(-.86,2.5,1.25); candelabra(.86,2.5,1.25)
for sg in(-1,1):
    for i in range(11): candle(sg*random.uniform(.55,1.25),random.uniform(1.2,2.1),0,random.uniform(.06,.24),random.uniform(.022,.034),L=.22 if i<4 else 0)
    for y in(3.9,6.5,9.1):
        for q in(-.12,0,.12): candle(sg*2.93,y+q,2.0,.12,.014,L=.35 if q==0 else 0)
# chandelier
for rr,z in((.62,4.35),(.36,4.65)):
    tube([(rr*math.cos(a),7.2+rr*math.sin(a),z) for a in np.linspace(0,6.2,40)],.022,gold,close=True)
    n=12 if rr>.5 else 7
    for i in range(n): a=6.283*i/n; candle(rr*math.cos(a),7.2+rr*math.sin(a),z+.02,.12,.014,L=.25 if i%4==0 else 0); tube([(rr*math.cos(a),7.2+rr*math.sin(a),z),(0,7.2,5.2)],.005,gold)
tube([(0,7.2,5.2),(0,7.2,6.4)],.012,gold)
# --- outside
sky=bpy.data.materials.new('sky'); sky.use_nodes=True; N=sky.node_tree.nodes;L=sky.node_tree.links;N.clear()
g=N.new('ShaderNodeTexCoord');sp=N.new('ShaderNodeSeparateXYZ');r=N.new('ShaderNodeValToRGB');e=N.new('ShaderNodeEmission');o=N.new('ShaderNodeOutputMaterial'); dv=N.new('ShaderNodeMath');dv.operation='DIVIDE';dv.inputs[1].default_value=9
cr=r.color_ramp; cr.elements[0].position=.08;cr.elements[0].color=hexc('#ffd9a0');cr.elements[1].position=.75;cr.elements[1].color=hexc('#c9405a'); q=cr.elements.new(.36); q.color=hexc('#ff8a5c')
L.new(g.outputs['Object'],sp.inputs[0]);L.new(sp.outputs['Z'],dv.inputs[0]);L.new(dv.outputs[0],r.inputs[0]);L.new(r.outputs[0],e.inputs[0]);e.inputs[1].default_value=1.7;L.new(e.outputs[0],o.inputs[0])
SK=obj('sky',[(-14,20,-2),(14,20,-2),(14,20,14),(-14,20,14)],[(0,1,2,3)],sky,False)
dk=mat('dk','#a8525a',1); 
HL=obj('hill',[(-12,18,-1)]+[(x,18,1.2+.5*math.sin(x*.7)+.25*math.sin(x*1.9)) for x in np.linspace(-12,12,40)]+[(12,18,-1)],[tuple(range(42))],dk,False)
for sg in(-1,1):
    x=sg*.95; tube([(x,14.5,0),(x+.05,14.5,2.4)],.05,black); lathe([(.0,3.9),(.12,3.4),(.2,2.6),(.22,1.6),(.14,.9),(0,.8)],black,20,lambda a,z:.12*math.sin(7*a+z*9),loc=(x,14.5,0))
SK.visible_shadow=False; HL.visible_shadow=False
light('SUN',(0,20,5),15,'#ffb27c',.012,rot=(math.radians(-71),0,math.radians(4)))
light('AREA',(0,YD+.8,2.2),170,'#ff8f68',2.3,rot=(-math.pi/2,0,0),sy=4)
light('AREA',(0,-2.2,4.8),200,'#3fc2d6',4,rot=(math.radians(38),0,0))
light('AREA',(-2.2,4.5,6),150,'#2fa9c4',2.5,rot=(0,0,0),sy=6); light('AREA',(2.2,4.5,6),150,'#2fa9c4',2.5,rot=(0,0,0),sy=6)
sp=light('SPOT',(-.5,1.5,3.2),70,'#d8f4ff'); sp.data.spot_size=.3; sp.data.spot_blend=.9; sp.data.shadow_soft_size=.1; sp.rotation_euler=(Vector((0,FY-.25,1.05))-Vector((-.5,1.5,3.2))).to_track_quat('-Z','Y').to_euler()
fk=light('AREA',(.8,-.6,3.0),45,'#ffd9c4',1,rot=(math.radians(35),0,.25))
fog((-3.3,-2.5,0),(3.3,YD+.6,6.4),.021,'#e8e0dc',.45)
camera((.0,-1.35,2.05),(0,5,1.42),52,960,1560)
render(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]))

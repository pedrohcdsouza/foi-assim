from kit import *
world('#123f52',.1); pal=mat('pl','#5d3222',.22,bump=.08,scale=9,var=.4,coat=.5)
box(-4,4,3.4,9.5,0,.62,pal,.02); planks(-4,4,3.4,9.4,.3,1.8,[pal,pew]); 
for o in list(bpy.context.collection.objects): pass
for i in range(27): box(-4+i*.3+.003,-4+i*.3+.297,3.4,9.4,.6,.64,random.choice([pal,pew]),.004)
box(-6,6,-4,10,-.3,-.06,black,0); par=mat('pa','#163c4a',.9)
box(-4.2,-4,-3,10,0,7,par,0); box(4,4.2,-3,10,0,7,par,0); box(-4,4,9.5,9.7,0,7,par,0); box(-4,4,-3,10,6.6,6.8,par,0)
curtain(-3.6,3.6,8.9,.6,6.2,red,9,.14)
for s in(-1,1): curtain(s*2.45-.75,s*2.45+.75,3.9,.62,6.2,red,11,.13); tube([(s*1.75,3.75,2.2),(s*2.3,3.65,1.95),(s*3.1,3.75,2.15)],.045,gold)
for k in range(5):
    x0=-2.6+k*1.04; V=[];F=[];n=24
    for i in range(n+1):
        for j in range(9): x=x0+1.04*i/n; t=j/8; V.append((x,3.75-.12*math.sin(t*9+i*.3)*.5,5.75-(.25+.75*math.sin(math.pi*i/n))*t))
    for i in range(n):
        for j in range(8): F.append((i*9+j,(i+1)*9+j,(i+1)*9+j+1,i*9+j+1))
    obj('band',V,F,red); tube([(x0+1.04*i/n,3.68,5.75-(.25+.75*math.sin(math.pi*i/n))) for i in range(n+1)],.025,gold)
box(-3.6,3.6,3.55,3.9,5.7,6.3,red,.04); box(-3.6,3.6,3.5,3.56,5.68,5.78,gold,.02)
for i in range(13): x=-1.9+i*.316; lathe([(0,0),(.055,.02),(.05,.1),(0,.12)],warmm,16,loc=(x,3.48,.66)); lathe([(.09,-.02),(.1,.05),(.07,.12)],gold,20,loc=(x,3.36,.62)) if i%1==0 else None
box(-4,4,3.33,3.42,.1,.6,wood,.02)
Z0=.64
# bau vertical aberto e vazio
B=mat('bau','#1d5560',.4,bump=.1,scale=10,var=.2,coat=.4); inn=mat('in','#0c1a22',.9); X0,X1,Y0,Y1=.25,1.15,5.6,6.4
box(X0,X1,Y1-.05,Y1,Z0,Z0+2.0,B,.01); box(X0,X0+.05,Y0,Y1,Z0,Z0+2.0,B,.01); box(X1-.05,X1,Y0,Y1,Z0,Z0+2.0,B,.01); box(X0-.04,X1+.04,Y0-.04,Y1+.04,Z0+2.0,Z0+2.1,B,.02); box(X0-.04,X1+.04,Y0-.04,Y1+.04,Z0,Z0+.1,B,.02); box(X0+.05,X1-.05,Y1-.07,Y1-.05,Z0+.1,Z0+2,inn,0)
box(0,.9,-.05,0,0,1.88,B,.015,loc=(X1,Y0,Z0+.1),rot=(0,0,-.75)); box(-.0,.05,-.9,0,0,0,B,0) if False else None
for z in(.3,1.0,1.7): 
    box(X0-.02,X0+.0,Y0,Y1,Z0+z,Z0+z+.05,gold,.004); box(.03,.87,-.065,-.05,z,z+.05,gold,.004,loc=(X1,Y0,Z0+.1),rot=(0,0,-.75))
st=mat('es','#ffc870',.3,1)
for k,(u,z) in enumerate(((.45,1.4),(.25,.75),(.65,.6))): 
    P=[((.13 if i%2==0 else .055)*math.sin(i*math.pi/5),0,(.13 if i%2==0 else .055)*math.cos(i*math.pi/5)) for i in range(10)]; c,s=math.cos(-.75),math.sin(-.75); obj('st',[(X1+u*c+.075*s+p[0]*c,Y0+u*s-.075*c+p[0]*s,Z0+.1+z+p[2]) for p in P],[tuple(range(10))],st,False)
# magico
MX,MY=-.55,5.35; X,Y,Z=body(MX,MY,black,1.08,'up',math.pi); Z=Z; 
for o in bpy.context.collection.objects:
    if o.name.startswith('sdf') and abs(o.location.x-MX)<.001 and abs(o.location.y-MY)<.001: o.location.z+=Z0
sdf(lambda P:ell(P,(0,-.02,.03),(.108,.122,.118)),(-.2,-.2,-.2),(.2,.2,.2),.014,black,loc=(MX,MY,Z+Z0)); lathe([(0,.36),(.125,.36),(.115,.1),(.2,.09),(.2,.075),(0,.07)],black,50,loc=(MX,MY,Z+Z0)); lathe([(.119,.11),(.12,.16)],red,40,loc=(MX,MY,Z+Z0))
lathe([(.08,1.5),(.24,1.4),(.36,.9),(.5,.25),(.49,.25),(.3,.9)],mat('cp','#8e2333',.7),100,lambda a,z:.07*math.sin(9*a)*(1.5-z),loc=(MX,MY+.34,Z0),sy=.4)
tube([(MX-.3,MY-.03,Z0+2.02),(MX-.5,MY-.1,Z0+2.3)],.013,ivory)
for i in range(3): sdf(lambda P:smin(ell(P,(0,0,0),(.05,.11,.05)),ell(P,(0,-.1,.04),(.032,.04,.032)),ell(P,(.12,.02,.04),(.12,.05,.012)),ell(P,(-.12,.02,.04),(.12,.05,.012)),k=.02),(-.27,-.17,-.09),(.27,.15,.12),.012,ivory,loc=(-1.3+i*.5,5.2-i*.1,Z0+2.6+.35*(i%2)),rot=(.4,random.uniform(-.4,.4),random.uniform(0,6)))
# fumaca de brilhos
for i in range(150): a=random.uniform(0,6.28); r_=abs(random.gauss(0,.35)); inst(pet[1] if False else bpy.data.objects['pt'],(.7+r_*math.cos(a),5.4+r_*math.sin(a)*.6,Z0+random.uniform(.1,2.3)),tuple(random.uniform(0,6) for _ in range(3)),random.uniform(.25,.6))
# plateia em silhueta
random.seed(5)
for r_ in range(3):
    for c in range(-4,5):
        x=c*.62+(r_%2)*.31; y=1.0+r_*.75
        if abs(x)<2.9 and random.random()<.93: person(x,y,.18+.0*r_,random.choice([dark,navy,black]),random.uniform(-.12,.12),random.random()<.0,random.uniform(-.15,.15),0,random.choice([black,pew,mat('h7','#8a6a4a',.7)])); box(x-.24,x+.24,y-.24,y-.16,.2,.72,red,.05)
foco((0,1.5,6.4),(MX,MY,1.7),5200,'#ffe2b8',.27); foco((1.5,1.5,6.4),(.7,5.8,1.6),4200,'#ffcf96',.26); foco((-3.4,4.6,6.2),(.2,6.6,1.5),2600,'#3fc2d6',.6); foco((3.4,4.6,6.2),(-.2,6.6,1.5),2400,'#ff7a66',.6)
light('AREA',(0,3.9,.75),110,'#ffb468',3,rot=(math.radians(-150),0,0),sy=.2); frio((0,-2.2,5),420,(0,3,1)); nevoa(4,9.4,6.6,.009); fim((0,-1.6,1.95),(0,5,2.1),54)

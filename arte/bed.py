import sys; from lib import *
reset(); from common import *
world('#123f52',.10)
wall=mat('wa','#1d5260',.9,bump=.4,scale=5,var=.3); sheet=mat('sh','#d9d3cc',.85,bump=.15,scale=8); quilt=mat('qu','#7a2a34',.85,bump=.25,scale=30,var=.2); velv=mat('ve','#164450',.9)
for i in range(-9,10):
    for j in range(24): box(i*.24+.003,i*.24+.237,-2.5+j*.45+(i%2)*.2,-2.5+j*.45+.444+(i%2)*.2,-.05,0,pew,.004)
box(-4,4,-3,8,-.2,-.06,black,0)
box(-4,4,4.6,4.8,0,5,wall,0); box(-2.7,-2.5,-3,4.8,0,5,wall,0); box(2.5,2.7,-3,4.8,0,5,wall,0); box(-4,4,-3,4.8,4.3,4.5,wall,0)
for i in range(26): box(-2.5+i*.2,-2.5+i*.2+.19,4.55,4.62,0,1.05,teal,.012)
box(-2.6,2.6,4.5,4.62,1.05,1.13,wood,.015)
# janela grande com lua e estrada ao longe
nk=mat('nk','#173a63',1,emit=.8); W0,W1,Z0,Z1=.35,1.95,1.35,3.55
box(W0,W1,4.56,4.6,Z0,Z1,nk,0)
moon=mat('mo','#ffe3bd',1,emit=6); lathe([(0,0),(.23,0),(.23,.01),(0,.01)],moon,50,loc=(1.45,4.55,3.05),rot=(math.pi/2,0,0))
hl=mat('hl','#0b2030',1); obj('m1',[(W0,4.548,Z0)]+[(x,4.548,1.95+.18*math.sin(x*4.2)+.1*math.sin(x*9)) for x in np.linspace(W0,W1,40)]+[(W1,4.548,Z0)],[tuple(range(42))],hl,False)
hl2=mat('hl2','#123349',1); obj('m2',[(W0,4.553,Z0)]+[(x,4.553,2.25+.2*math.sin(x*3+2)+.06*math.sin(x*11)) for x in np.linspace(W0,W1,40)]+[(W1,4.553,Z0)],[tuple(range(42))],hl2,False)
st=mat('stt','#ffffff',1,emit=8)
for i in range(38): x,z=random.uniform(W0+.05,W1-.05),random.uniform(2.55,3.5); lathe([(0,0),(random.uniform(.003,.007),0),(0,.002)],st,6,loc=(x,4.55,z),rot=(math.pi/2,0,0))
for x in(W0-.05,(W0+W1)/2-.025,W1): box(x,x+.05,4.46,4.6,Z0,Z1,pew,.01)
for z in(Z0-.05,(Z0+Z1)/2,Z1): box(W0-.08,W1+.08,4.46,4.6,z,z+.05,pew,.01)
curtain(-.35,.42,4.36,.35,3.85,velv,16,.06); curtain(1.88,2.48,4.36,.35,3.85,velv,16,.06); tube([(-.45,4.36,3.88),(2.5,4.36,3.88)],.03,gold)
# cama: cabeceira ao fundo
BX0,BX1,BY0,BY1=-1.55,.95,1.35,4.05
for x in(BX0-.03,BX1+.03): lathe([(.05,0),(.065,.05),(.04,.12),(.045,1.5),(.075,1.56),(.05,1.63),(.07,1.72),(0,1.8)],gold,20,loc=(x,BY1+.1,0)); lathe([(.05,0),(.06,.05),(.04,.12),(.045,.72),(.075,.78),(0,.88)],gold,20,loc=(x,BY0-.04,0))
xm=(BX0+BX1)/2; hw=(BX1-BX0)/2
tube([(xm+hw*math.cos(t),BY1+.1,1.5+.5*math.sin(t)) for t in np.linspace(0,math.pi,40)],.028,gold)
for i in range(1,12): x=BX0+i*(BX1-BX0)/12; tube([(x,BY1+.1,.5),(x,BY1+.1,1.5+.5*math.sqrt(max(0,1-((x-xm)/hw)**2)))],.012,gold)
for z in(.62,1.2): tube([(BX0,BY1+.1,z),(BX1,BY1+.1,z)],.016,gold)
box(BX0,BX1,BY0,BY1,.22,.62,sheet,.08)
# lencol/colcha com volume: corpo dela dormindo do lado esquerdo; lado direito vazio
N1,N2=130,130; V=[];F=[]
def body_h(x,y):
    d=(x+.95+.06*math.sin(y*3))/.27; h=.0
    if y<3.35: h=.26*math.exp(-d*d)*(.62+.38*math.exp(-((y-2.55)/.35)**2)+.25*math.exp(-((y-3.1)/.25)**2))*min(1,(y-1.4)/.3)
    return h
for i in range(N1+1):
    for j in range(N2+1):
        x=BX0-.14+(BX1-BX0+.28)*i/N1; y=BY0-.1+(3.3-BY0+.1)*j/N2
        ed=max(0,(BX0+.02)-x,(x-BX1+.02)); ef=max(0,BY0+.02-y); z=.645+max(0,body_h(x,y))-(ed*3.2)-(ef*3.6)+.012*math.sin(x*13+4*math.sin(y*2))*math.sin(y*6+x*3)+.008*math.sin(x*31+y*17)
        V.append((x,y,z))
for i in range(N1):
    for j in range(N2): F.append((i*(N2+1)+j,(i+1)*(N2+1)+j,(i+1)*(N2+1)+j+1,i*(N2+1)+j+1))
obj('colcha',V,F,quilt)
box(BX0-.03,BX1+.03,3.02,3.32,.655,.69,sheet,.02)
def pillow(x,y,dent=0):
    sdf(lambda P:(np.abs(P[...,0]/.44)**3.2+np.abs(P[...,1]/.27)**3.2+np.abs(P[...,2]/(.13-dent*np.exp(-(P[...,0]**2+P[...,1]**2)/.03)))**2.2-1)*.06,(-.52,-.34,-.2),(.52,.34,.2),.018,sheet,loc=(x,y,.8),rot=(.28,0,0))
pillow(-.98,3.68,.05); pillow(.35,3.68)
# ela: cabelo espalhado e rosto de lado, braco sobre o lado vazio
sdf(lambda P:smin(ell(P,(0,0,0),(.095,.12,.105)),k=.02),(-.16,-.18,-.16),(.16,.18,.16),.012,skin,loc=(-.92,3.56,.93),rot=(-1.1,.5,0))
sdf(lambda P:smin(ell(P,(0,.02,.02),(.12,.125,.11)),ell(P,(-.14,.05,-.03),(.13,.1,.05)),ell(P,(-.05,.13,-.02),(.14,.09,.06)),ell(P,(-.22,-.05,-.06),(.09,.12,.035)),k=.05),(-.36,-.25,-.16),(.2,.28,.18),.013,black,loc=(-.96,3.6,.95),rot=(-.35,0,0))
sdf(lambda P:smin(cap(P,(-.72,3.2,.85),(-.28,3.02,.755),.052,.042),cap(P,(-.28,3.02,.755),(.12,3.1,.745),.04,.03),ell(P,(.19,3.11,.735),(.065,.045,.022)),k=.03),(-.85,2.85,.65),(.35,3.35,1.0),.012,skin)
# criado-mudo em primeiro plano, com o celular aceso
NX,NY=.50,.93
box(NX-.42,NX+.42,NY-.32,NY+.32,.12,.92,wood,.02); box(NX-.47,NX+.47,NY-.37,NY+.37,.92,.97,wood,.018)
for z in(.28,.62): box(NX-.37,NX+.37,NY-.345,NY-.32,z,z+.23,wood,.012); lathe([(0,0),(.022,.005),(.03,.02),(0,.03)],gold,16,loc=(NX,NY-.345,z+.115),rot=(math.pi/2,0,0))
for x in(-.36,.36): lathe([(.025,0),(.04,.06),(.05,.12)],wood,14,loc=(NX+x,NY-.26,0))
PZ=.975
scr=mat('scr','#57b6cc',1,emit=1.6); bub=mat('bub','#ffffff',1,emit=5)
def phone(cx,cy,cz,rot):
    from mathutils import Matrix
    M=Matrix.Translation((cx,cy,cz))@Matrix.Rotation(rot[2],4,'Z')@Matrix.Rotation(rot[0],4,'X')
    for a in((-.082,.082,-.165,.165,0,.014,black,.006),(-.075,.075,-.156,.156,.0145,.0155,scr,0),(-.055,.045,.0,.055,.016,.0168,bub,.004),(-.02,.06,-.075,-.025,.016,.0168,bub,.004)): box(*a).matrix_world=M
phone(NX-.17,NY-.05,PZ+.13,(math.radians(62),0,.32)); box(NX-.24,NX-.1,NY+.05,NY+.09,PZ,PZ+.17,wood,.01)
light('POINT',(NX-.12,NY-.22,PZ+.2),5,'#8fe3f2',.06)
# abajur aceso baixo, porta-retrato virado, alianca, copo dagua
shade=mat('shd','#ffb070',.9,emit=1.6); lathe([(.10,0),(.11,.02),(.03,.05),(.05,.16),(.055,.2),(.015,.27),(.012,.38)],gold,30,loc=(NX+.2,NY+.12,PZ)); lathe([(.2,.33),(.125,.6)],shade,50,lambda a,z:.02*math.cos(24*a),loc=(NX+.2,NY+.12,PZ)); light('POINT',(NX+.2,NY+.12,PZ+.44),22,'#ff9d5c',.05)
gl=mat('gl','#ffffff',.03); gl.node_tree.nodes['Principled BSDF'].inputs['Transmission Weight'].default_value=1
lathe([(0,.004),(.038,.004),(.046,.13),(.042,.13),(.034,.014),(0,.014)],gl,30,loc=(NX+.03,NY-.24,PZ))
tube([(NX+.2+.024*math.cos(a),NY-.24+.024*math.sin(a),PZ+.007) for a in np.linspace(0,6.1,24)],.006,gold,close=True)
# relogio de parede 23h
cx,cz=-1.0,2.75; lathe([(0,0),(.26,0),(.3,.02),(.3,.05),(.26,.07),(.25,.05),(0,.05)],gold,50,loc=(cx,4.6,cz),rot=(math.pi/2,0,0)); lathe([(0,.055),(.25,.055)],ivory,50,loc=(cx,4.6,cz),rot=(math.pi/2,0,0))
for k in range(12): a=k*math.pi/6; tube([(cx+.2*math.sin(a),4.53,cz+.2*math.cos(a)),(cx+.23*math.sin(a),4.53,cz+.23*math.cos(a))],.006,black)
tube([(cx,4.525,cz),(cx-.12*math.sin(math.pi/6),4.525,cz+.12*math.cos(math.pi/6))],.010,black); tube([(cx,4.52,cz),(cx,4.52,cz+.19)],.007,black)
# chinelos dele, vazios, e tapete
rug=mat('rug','#8b3a3f',.95,bump=.4,scale=50,var=.3); box(-1.5,.4,-.6,1.05,0,.018,rug,.006); 
for q in range(3): m=.08+.1*q; tube([(-1.5+m,-.6+m,.02),(.4-m,-.6+m,.02),(.4-m,1.05-m,.02),(-1.5+m,1.05-m,.02)],.008,gold,close=True)
for x in(-.42,-.2): sdf(lambda P:np.minimum(smin(ell(P,(0,-.07,.015),(.05,.09,.016)),ell(P,(0,.06,.015),(.055,.09,.016)),k=.03),np.maximum(ell(P,(0,.07,.03),(.065,.085,.055)),-ell(P,(0,.05,.025),(.052,.09,.042)))),(-.1,-.2,-.01),(.1,.2,.1),.01,velv,loc=(x,.7,.02),rot=(0,0,.12))
# flores e quadro do casal
lathe([(.0,0),(.07,0),(.09,.08),(.05,.2),(.06,.26)],teal,30,loc=(-1.95,3.9,.0)); 
mn=aim(light('AREA',(2.3,4.2,3.6),260,'#9fd4ff',.9),(-.4,2.2,.6)); 
aim(light('SPOT',(1.3,4.3,3.4),420,'#bfe4ff'),(-.3,1.8,.5)).data.spot_size=.9
light('AREA',(-1.5,-2.0,3.2),75,'#2fa9c4',2,rot=(math.radians(40),0,0)); light('AREA',(-2.2,2.5,3.9),80,'#2f7fa0',2,rot=(0,-.4,0))
fog((-2.45,-2.4,0),(2.45,4.4,4.2),.022,'#cfe2ea',.4)
camera((-.12,-2.35,1.95),(-.08,3,1.38),54,960,1560)
render(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]))

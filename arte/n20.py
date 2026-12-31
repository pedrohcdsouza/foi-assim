from kit import *
world('#1b4a68',.2); ceu((('0','#e07858'),('.09','#7a4460'),('.28','#1d4468'),('1','#071d33')),90,62,.95,estrelas=170,lua=(-24,44,3.4))
_w=open('whale.py').read(); exec(_w[_w.index('def H(x,y)'):_w.index('xs=np.linspace')])
xs=np.linspace(-1,1,320); ys=np.concatenate([np.linspace(-3,24,400),np.geomspace(24.2,90,110)]); V=[];F=[]
for y in ys:
    hw=5+abs(y+3)*.75
    for x in xs*hw: V.append((x,y,H(x,y)*(1.25 if y<30 else 37/y)))
n=len(xs)
for j in range(len(ys)-1):
    for i in range(n-1): F.append((j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i))
obj('mar',V,F,mat('sea','#0a3448',.1,bump=.35,scale=2.2))
# rochedo e farol
rc=mat('rc','#3a4650',.85,bump=.9,scale=3,var=.4); fo=mat('fo','#e2dace',.92,bump=.0); 
def pedra(P,sd,R): 
    g=np.sin(P[...,0]*1.7+sd)*np.sin(P[...,1]*1.9+sd*2)*np.sin(P[...,2]*2.1+sd*3)*.32+np.sin(P[...,0]*4.3+sd)*np.sin(P[...,2]*4.9)*np.sin(P[...,1]*3.7)*.13; return ell(P,(0,0,0),R)+g
sdf(lambda P:pedra(P,1,(4.6,3.2,3.0)),(-5.5,-4,-1.5),(5.5,4,3.8),.11,rc,loc=(3.9,15,-.3)); sdf(lambda P:pedra(P,4,(2.6,1.8,1.5)),(-3.4,-2.6,-1),(3.4,2.6,2.3),.08,rc,loc=(1.3,12.6,-.2)); 
for x,y,s in((-.4,10.6,.7),(-1.5,12,.55),(.6,9.4,.5),(2.7,9.8,.9)): sdf(lambda P:pedra(P,x*3,(1,1,1)),(-1.5,-1.5,-1),(1.5,1.5,1.6),.08,rc,loc=(x,y,-.05),scale=(s,s*.8,s))
FX,FY_,FZ=3.3,14.6,2.5
prof=[(1.0,0),(.95,.3),(.8,2.6),(.68,5.0),(.62,6.3)]; 
for k in range(6):
    t0,t1=k/6,(k+1)/6; r_=lambda t:np.interp(t*6.3,[p[1] for p in prof],[p[0] for p in prof]); lathe([(r_(t0),t0*6.3),(r_((t0+t1)/2),(t0+t1)*3.15),(r_(t1),t1*6.3)],red if k%2 else ivory,60,loc=(FX,FY_,FZ))
lathe([(.6,6.3),(.95,6.38),(.95,6.5),(.55,6.5)],black,50,loc=(FX,FY_,FZ))
for k in range(18): a=k*math.pi/9; tube([(FX+.9*math.cos(a),FY_+.9*math.sin(a),FZ+6.5),(FX+.9*math.cos(a),FY_+.9*math.sin(a),FZ+6.95)],.014,black)
tube([(FX+.9*math.cos(a),FY_+.9*math.sin(a),FZ+6.95) for a in np.linspace(0,6.2,40)],.02,black,close=True)
lathe([(0,6.55),(.3,6.6),(.36,6.95),(.3,7.3),(0,7.35)],mat('lz','#ffe2a8',1,emit=22),40,loc=(FX,FY_,FZ)); 
for k in range(8): a=k*math.pi/4; tube([(FX+.5*math.cos(a),FY_+.5*math.sin(a),FZ+6.5),(FX+.5*math.cos(a),FY_+.5*math.sin(a),FZ+7.45)],.022,black)
lathe([(.64,7.45),(.5,7.6),(.15,7.95),(.06,8.1),(0,8.3)],red,40,loc=(FX,FY_,FZ)); quente((FX,FY_-.7,FZ+6.95),700,'#ffc878',.2)
for z,a in((1.6,-1.7),(3.6,-1.45)): lathe([(0,0),(.13,0),(0,.02)],warmm,16,loc=(FX+.84*math.cos(a),FY_+.88*math.sin(a),FZ+z),rot=(math.pi/2,0,0))
# feixe de luz: cone translucido
fx=bpy.data.materials.new('feixe'); fx.use_nodes=True; N=fx.node_tree.nodes;L=fx.node_tree.links;N.clear(); e=N.new('ShaderNodeEmission'); e.inputs[0].default_value=hexc('#ffd9a0'); e.inputs[1].default_value=1.0; t=N.new('ShaderNodeBsdfTransparent'); m=N.new('ShaderNodeMixShader'); o=N.new('ShaderNodeOutputMaterial'); tc=N.new('ShaderNodeTexCoord'); sx=N.new('ShaderNodeSeparateXYZ'); r=N.new('ShaderNodeMapRange'); r.inputs[1].default_value=0; r.inputs[2].default_value=17; r.inputs[3].default_value=.32; r.inputs[4].default_value=0
L.new(tc.outputs['Object'],sx.inputs[0]);L.new(sx.outputs['Z'],r.inputs[0]);L.new(r.outputs[0],m.inputs[0]);L.new(t.outputs[0],m.inputs[1]);L.new(e.outputs[0],m.inputs[2]);L.new(m.outputs[0],o.inputs[0])
d=Vector((-1,-.12,-.10)); 
for k in(1,.55): q=lathe([(.22*k,0),(2.9*k,17)],fx,60,loc=(FX,FY_,FZ+6.95),rot=tuple(d.to_track_quat('Z','Y').to_euler())); q.visible_shadow=False
# navio ao longe, vindo
NX,NY=-4.6,19.5; cas=mat('nc','#1a222c',.5); sup=mat('ns','#d9cdbd',.6)
P=[]; 
V=[];F=[];m_=12;S=30
for s in range(S):
    u=s/(S-1); y=(u-.5)*7; w=.95*(1-max(0,(u-.7)/.3)**2.2)*(.75+.25*min(1,u/.12)); 
    for k in range(m_): tt=k/(m_-1)*2-1; V.append((w*math.copysign(abs(tt)**.5,tt),y,-.6+(1.5+.5*u*u)*abs(tt)**3))
for s in range(S-1):
    for k in range(m_-1): F.append((s*m_+k,s*m_+k+1,(s+1)*m_+k+1,(s+1)*m_+k))
P.append(obj('nv',V,F,cas)); P.append(box(-.85,.85,-3.3,2.6,.85,.95,sup,.02))
for z,a,b,w in((.95,-2.4,1.4,.65),(1.5,-1.9,1.0,.55),(2.05,.1,.9,.45)): P.append(box(-w,w,a,b,z,z+.55,sup,.04)); P+= [box(w-.01,w+.02,a+.2+q*.42,a+.42+q*.42,z+.2,z+.38,warmm,0) for q in range(int((b-a-.3)/.42))]; P+=[box(-w+.15+q*.3,-w+.3+q*.3,b-.01,b+.02,z+.2,z+.38,warmm,0) for q in range(int((2*w-.2)/.3))]
for y in(-1.4,-.4): P.append(lathe([(.2,2.0),(.2,3.1),(.17,3.1)],red,30,loc=(0,y,0)))
P.append(tube([(0,1.9,.9),(0,1.9,3.2)],.03,black)); P.append(lathe([(0,0),(.05,.0),(0,.06)],warmm,10,loc=(0,1.9,3.2)))
E0=bpy.data.objects.new('nav',None); bpy.context.collection.objects.link(E0)
for p in P: p.parent=E0
E0.location=(NX,NY,.05); E0.rotation_euler=(.03,.05,-1.95); E0.scale=(1.05,)*3
for k in range(500):
    x,y,s=random.choice(((-.4,10.6,.8),(-1.5,12,.7),(.6,9.4,.6),(2.7,9.8,1.0),(1.3,12.0,2.2))); a=random.uniform(math.pi,2*math.pi); r_=s*random.uniform(.9,1.25)
    if k==0: gt=sdf(lambda P:np.linalg.norm(P,axis=-1)-.05,(-.07,-.07,-.07),(.07,.07,.07),.02,mat('gt','#eaf6f6',.3),loc=(0,-60,0))
    X_,Y_=x+r_*math.cos(a),y+r_*.8*math.sin(a); inst(gt,(X_,Y_,float(H(X_,Y_))*1.25+abs(random.gauss(0,.22))),(0,0,0),random.uniform(.12,.75))
foco((FX,FY_,FZ+6.9),(NX,NY,1),9000,'#ffd9a0',.35); aim(light('AREA',(-22,30,30),9000,'#8fc0f0',6),(0,14,0)); aim(light('AREA',(6,-2,9),900,'#3fb4c8',5),(3,14,3)); aim(light('AREA',(14,30,6),2600,'#ff8a60',5),(3,14,3)); frio((0,-3,6),260,(0,8,0),4)
fim((-.3,-2.6,2.4),(-.05,14,4.6),50)

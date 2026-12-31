import sys; from lib import *
reset(); from common import *
world('#ff9a78',.22)
# ceu
sky=bpy.data.materials.new('sky'); sky.use_nodes=True; N=sky.node_tree.nodes;L=sky.node_tree.links;N.clear()
g=N.new('ShaderNodeTexCoord');sp=N.new('ShaderNodeSeparateXYZ');r=N.new('ShaderNodeValToRGB');e=N.new('ShaderNodeEmission');o=N.new('ShaderNodeOutputMaterial');dv=N.new('ShaderNodeMath');dv.operation='DIVIDE';dv.inputs[1].default_value=60
cr=r.color_ramp; cr.elements[0].position=0;cr.elements[0].color=hexc('#ffd9a0');cr.elements[1].position=1;cr.elements[1].color=hexc('#123f50')
for p,c in((.16,'#ff9a68'),(.38,'#d9586a'),(.66,'#4b4a66')): q=cr.elements.new(p); q.color=hexc(c)
L.new(g.outputs['Object'],sp.inputs[0]);L.new(sp.outputs['Z'],dv.inputs[0]);L.new(dv.outputs[0],r.inputs[0]);L.new(r.outputs[0],e.inputs[0]);e.inputs[1].default_value=1.0;L.new(e.outputs[0],o.inputs[0])
S=obj('sky',[(-90,95,-4),(90,95,-4),(90,95,80),(-90,95,80)],[(0,1,2,3)],sky,False); S.visible_shadow=False
sun=mat('sun','#ffe9c4',1,emit=7); q=lathe([(0,0),(6.2,0),(6.2,.05),(0,.05)],sun,60,loc=(6,93,8.5),rot=(math.pi/2,0,0)); q.visible_shadow=False
cl=[mat('cl%d'%i,c,1,emit=.42) for i,c in enumerate(['#ffb08a','#d9667a','#8a4f6c'])]
for i in range(15):
    z=random.uniform(12,46); x=random.uniform(-34,34); w=random.uniform(6,15)
    def f(P,w=w): return smin(*[ell(P,(k*w*.32+random.Random(i*9+k).uniform(-1,1),0,random.Random(i*7+k).uniform(-.3,.5)),(w*.34*(1-.16*abs(k)),1.5,.75*(1-.18*abs(k)))) for k in(-2,-1,0,1,2)],k=.9)
    c=sdf(f,(-w*1.2,-2,-1.6),(w*1.2,2,2),.42,cl[min(2,int((z-12)/11))],loc=(x,86,z)); c.visible_shadow=False
for sg,h,m in((-1,5.5,'#5c3f59'),(1,3.6,'#7d4a5c')):
    mm=mat('ilha','%s'%m,1); n=50; I=obj('ilha',[(sg*46,80,-2)]+[(sg*(46-34*t),80,h*math.sin(t*3.1)**.8*(1+.3*math.sin(t*19))) for t in np.linspace(.001,.999,n)]+[(sg*12,80,-2)],[tuple(range(n+2))],mm,False); I.visible_shadow=False
# mar
def H(x,y): 
    return .20*np.sin(x*.55+y*.35)+.15*np.sin(-x*.4+y*.8+1)+.09*np.sin(x*1.5+y*1.1+2)+.05*np.sin(x*2.9-y*2.2)+.028*np.sin(x*5.3+y*4.1)+.016*np.sin(-x*9+y*7.7)
xs=np.linspace(-1,1,330); ys=np.concatenate([np.linspace(-3,22,420),np.geomspace(22.2,90,120)]); V=[];F=[]
WX,WY=-1.55,10.5
for y in ys:
    hw=5+abs(y+3)*.75
    for x in xs*hw:
        d=math.hypot(x-WX,(y-WY)); z=H(x,y)*(1 if y<30 else 30/y)+.42*math.exp(-((d-1.9)/.45)**2)+.16*math.exp(-((d-3.4)/.4)**2)-.3*math.exp(-(d/1.2)**2); V.append((x,y,z))
n=len(xs)
for j in range(len(ys)-1):
    for i in range(n-1): F.append((j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i))
sea=mat('sea','#0a3a48',.09,bump=.35,scale=2.2); sea.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value=.7
obj('mar',V,F,sea)
# baleia jubarte saltando: eixo curvo
wh=mat('wh','#123848',.24,bump=.12,scale=6,var=.25,coat=.6); bel=mat('bel','#e8d3c0',.4,sss=.1)
T=np.linspace(0,1,26); ang=np.radians(82-34*T); step=.262
C=[np.array([0.,0.,-1.5])]
for a in ang[:-1]: C.append(C[-1]+step*np.array([math.cos(a)*.95,-.18*math.cos(a),math.sin(a)]))
C=np.array(C); R=np.interp(T,[0,.12,.35,.6,.75,.88,.96,1],[.42,.62,.95,.98,.86,.6,.34,.1])
def whale(P):
    d=None
    for i in range(0,25): 
        e=cap(P,C[i],C[i+1],R[i],R[i+1]); d=e if d is None else smin(d,e,k=.16)
    h=C[20]; return d
lo,hi=(-1.4,-1.7,-1.6),(4.6,1.4,5.6)
W=sdf(whale,lo,hi,.062,wh,loc=(WX,WY,-.15))
# ventre com sulcos: colorir faces voltadas para frente/baixo do eixo
W.data.materials.append(bel); me=W.data
cen=np.zeros(len(me.polygons)*3); me.polygons.foreach_get('center',cen); cen=cen.reshape(-1,3); nor=np.zeros(len(me.polygons)*3); me.polygons.foreach_get('normal',nor); nor=nor.reshape(-1,3)
idx=np.argmin(((cen[:,None,:]-C[None])**2).sum(-1),1); tan=np.gradient(C,axis=0); tan/=np.linalg.norm(tan,axis=1,keepdims=True)
t=tan[idx]; side=np.array([0,-1.,0]); up=np.cross(t,side); up/=np.linalg.norm(up,axis=1,keepdims=True); rad=cen-C[idx]; rad-= (rad*t).sum(1,keepdims=True)*t; rad/=np.linalg.norm(rad,axis=1,keepdims=True)+1e-6
a1=(rad*up).sum(1); a2=(rad@side); ph=np.arctan2(a2,a1)   # 0 = lado de baixo
s_=idx/25; bmask=(np.abs(ph)<1.22)&(s_>.18)&(s_<.97)
me.polygons.foreach_set('material_index',bmask.astype(np.int32)); me.update()
co=np.zeros(len(me.vertices)*3); me.vertices.foreach_get('co',co); co=co.reshape(-1,3); iv=np.argmin(((co[:,None,:]-C[None])**2).sum(-1),1); tv=tan[iv]; uv=np.cross(tv,side); uv/=np.linalg.norm(uv,axis=1,keepdims=True); rv=co-C[iv]; rv-=(rv*tv).sum(1,keepdims=True)*tv; rn=np.linalg.norm(rv,axis=1,keepdims=True)+1e-6; rr=rv/rn; pv=np.arctan2(rr@side,(rr*uv).sum(1)); sv=iv/25
g_=(np.abs(pv)<1.15)&(sv>.35)&(sv<.95); co-= rr*(np.where(g_,.032*(np.cos(pv*22)*.5+.5),0))[:,None]; me.vertices.foreach_set('co',co.ravel()); me.update()
def nada(base,dirs,ln,wd,m):
    b=np.array(base,float);d=np.array(dirs,float);d/=np.linalg.norm(d); 
    def f(P):
        o=None
        for k in range(9):
            t0,t1=k/9,(k+1)/9; bend=lambda t:b+d*ln*t+np.array([-.35*t*t,0,-.45*t*t])*ln*.5; w=lambda t:wd*(.55+1.1*t-1.5*t**2.2)+.03; e=cap(P,bend(t0),bend(t1),max(.03,w(t0)),max(.03,w(t1))); o=e if o is None else smin(o,e,k=.05)
        return o
    p2=b+d*ln; lo=np.minimum(b,p2)-1.3;hi=np.maximum(b,p2)+.8; return sdf(f,lo,hi,.05,m,loc=(WX,WY,-.15))
c=C[14]; nada(c+np.array([.35,-.75,-.1]),(.45,-.85,.12),2.1,.30,wh); nada(c+np.array([-.3,.7,.1]),(-.75,.45,.42),2.0,.30,wh)
for k in range(26):
    i=random.randint(18,24); th=random.uniform(-2.6,2.6); up_=np.cross(tan[i],side); up_/=np.linalg.norm(up_); p=C[i]+(math.cos(th)*up_+math.sin(th)*side)*(R[i]+.01); 
    if abs(th)>1.1: sdf(lambda P:ell(P,(0,0,0),(.055,.055,.055)),(-.08,-.08,-.08),(.08,.08,.08),.03,wh,loc=tuple(p+np.array([WX,WY,-.15])))
i=19; ey=C[i]+side*(R[i]*.93)+np.array([.12,0,-.28]); sdf(lambda P:ell(P,(0,0,0),(.075,.05,.06)),(-.1,-.08,-.1),(.1,.08,.1),.02,black,loc=tuple(ey+np.array([WX,WY,-.15])))
# respingos
wt=mat('wt','#eaf6f6',.12,sss=.3); dp=sdf(lambda P:np.linalg.norm(P,axis=-1)-.05,(-.07,-.07,-.07),(.07,.07,.07),.02,wt,loc=(0,-60,0))
for k in range(1500):
    a=random.uniform(0,6.283); r0=abs(random.gauss(1.25,.35)); h=abs(random.gauss(0,1))*1.35*math.exp(-abs(r0-1.2)); rr_=r0+h*.42
    inst(dp,(WX+.1+rr_*math.cos(a),WY+rr_*math.sin(a)*.9,h+.1),(0,0,0),random.uniform(.25,1.5)*(1-min(.75,h*.22)))
for k in range(260): 
    i=random.randint(6,24); p=C[i]+np.array([random.gauss(0,.9),random.gauss(-.3,.8),-random.uniform(0,2.3)]); inst(dp,tuple(p+np.array([WX,WY,.2])),(0,0,0),random.uniform(.2,.75))
fo=mat('foam','#dcefee',.6)
for k in range(700):
    a=random.uniform(0,6.283); r0=1.5+abs(random.gauss(0,.8)); x,y=WX+r0*math.cos(a),WY+r0*math.sin(a); inst(dp,(x,y,float(H(x,y))+.42*math.exp(-((r0-1.9)/.45)**2)),(0,0,0),(random.uniform(1,3.5),random.uniform(1,3),.5))
# barco pequeno de passeio, ainda de pe
BX,BY=1.35,7.9
hullm=mat('hu','#efe4d6',.35,var=.08); trim=mat('tr','#a02c3a',.35); deck=mat('dk','#7a4a2e',.5,var=.3)
st_=np.linspace(0,1,34); V=[];F=[]; m_=14
for s in st_:
    y=(s-.5)*3.4; w=.62*(1-max(0,(s-.55)/.45)**2.4)*(.86+.14*min(1,s/.2)); kz=-.42+.5*max(0,(s-.6)/.4)**2; tz=.42+.34*s*s
    for k in range(m_): t=k/(m_-1)*2-1; V.append((w*math.copysign(abs(t)**.62,t),y,kz+(tz-kz)*abs(t)**2.2))
for i in range(33):
    for k in range(m_-1): F.append((i*m_+k,i*m_+k+1,(i+1)*m_+k+1,(i+1)*m_+k))
F.append(tuple(range(m_))); hull=obj('casco',V,F,hullm); 
P=[]
P.append(hull)
for q in(0,m_-1): P.append(tube([V[i*m_+q] for i in range(34)],.032,trim))
P.append(tube([(V[i*m_+m_-2][0]+.004,V[i*m_+m_-2][1],V[i*m_+m_-2][2]) for i in range(34)],.018,trim))
P.append(box(-.55,.55,-1.65,.9,.27,.31,deck,0)); P.append(box(-.36,.36,-.55,.5,.31,1.12,hullm,.03)); P.append(box(-.47,.47,-.75,.68,1.12,1.19,trim,.03))
warm=mat('wrm','#ffbf73',1,emit=7)
for y in(-.32,.02,.34): P.append(box(.355,.372,y-.12,y+.12,.68,.98,warm,.01)); P.append(box(-.372,-.355,y-.12,y+.12,.68,.98,warm,.01))
for x in(-.18,.18): P.append(box(x-.13,x+.13,-.572,-.555,.68,.98,warm,.01))
P.append(tube([(0,.1,1.19),(0,.1,2.0)],.02,deck)); P.append(tube([(0,.1,1.95),(0,1.62,.8)],.006,black)); P.append(tube([(0,.1,1.95),(0,-1.62,.45)],.006,black))
P.append(tube([(.13*math.cos(a)+.0,-.6,.5+.13*math.sin(a)) for a in np.linspace(0,6.1,24)],.035,trim,close=True))
for t in np.linspace(.08,.92,8):
    zz=1.95+(.45-1.95)*t; y=.1-1.72*t; P.append(sdf(lambda Q:np.linalg.norm(Q,axis=-1)-.028,(-.04,-.04,-.04),(.04,.04,.04),.012,warm,loc=(0,y,zz-.03)))
fl=[(0,.1,2.0),(0,-.32,1.93),(0,.1,1.82)]; P.append(obj('flag',fl,[(0,1,2)],coral,False))
P.append(light('POINT',(0,-.9,.9),14,'#ffb060',.08))
E0=bpy.data.objects.new('barco',None); bpy.context.collection.objects.link(E0)
for p in P: p.parent=E0
E0.location=(BX,BY,.33); E0.rotation_euler=(.05,-.07,.62); 
# gaivotas
for k in range(9):
    x,y,z=random.uniform(-3,6),random.uniform(16,26),random.uniform(6.5,11.5); s=random.uniform(.35,.6); a=random.uniform(-.4,.4)
    tube([(x+s*t*math.cos(a),y,z+s*(.42*math.sin(abs(t)*2.5)-.1*abs(t))) for t in np.linspace(-1,1,17)],.03,black)
light('SUN',(0,0,0),5.5,'#ff9d64',.03,rot=(math.radians(-79),0,math.radians(-7)))
aim(light('AREA',(-5,1,7),900,'#3fb4c8',5),(WX,WY,2)); aim(light('AREA',(5,2,5),500,'#ff9a78',3),(WX,WY,3)); aim(light('AREA',(0,-2,4),160,'#7fd4de',3),(BX,BY,.6))
camera((0,-2.2,2.3),(-.1,10,2.55),50,960,1560)
render(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]))

import sys; from lib import *
reset(); from common import *
_w=open('whale.py').read()
def ceu(cols=(('0','#ffd9a0'),('.2','#ff9a68'),('.5','#d9586a'),('.85','#4b4a66'),('1','#123f50')),y=60,h=45,emit=1.3,sol=None,lua=None,estrelas=0):
    m=bpy.data.materials.new('ceu'); m.use_nodes=True; N=m.node_tree.nodes;L=m.node_tree.links;N.clear()
    g=N.new('ShaderNodeTexCoord');s=N.new('ShaderNodeSeparateXYZ');r=N.new('ShaderNodeValToRGB');e=N.new('ShaderNodeEmission');o=N.new('ShaderNodeOutputMaterial');d=N.new('ShaderNodeMath');d.operation='DIVIDE';d.inputs[1].default_value=h
    c=r.color_ramp; c.elements[0].position=0;c.elements[0].color=hexc(cols[0][1]);c.elements[1].position=1;c.elements[1].color=hexc(cols[-1][1])
    for p,q in cols[1:-1]: k=c.elements.new(float(p));k.color=hexc(q)
    L.new(g.outputs['Object'],s.inputs[0]);L.new(s.outputs['Z'],d.inputs[0]);L.new(d.outputs[0],r.inputs[0]);L.new(r.outputs[0],e.inputs[0]);e.inputs[1].default_value=emit;L.new(e.outputs[0],o.inputs[0])
    obj('ceu',[(-90,y,-6),(90,y,-6),(90,y,70),(-90,y,70)],[(0,1,2,3)],m,False).visible_shadow=False
    if sol: x,z,R=sol; lathe([(0,0),(R,0),(R,.03),(0,.03)],mat('sol','#ffe9c4',1,emit=7),60,loc=(x,y-1,z),rot=(math.pi/2,0,0)).visible_shadow=False
    if lua: x,z,R=lua; lathe([(0,0),(R,0),(R,.03),(0,.03)],mat('lua','#ffeccc',1,emit=4),60,loc=(x,y-1,z),rot=(math.pi/2,0,0)).visible_shadow=False
    if estrelas:
        st=mat('est','#ffffff',1,emit=6)
        for i in range(estrelas): lathe([(0,0),(random.uniform(.05,.12)*y/60,0),(0,.02)],st,5,loc=(random.uniform(-.55,.55)*y,y-.6,random.uniform(.2,1)*h),rot=(math.pi/2,0,0)).visible_shadow=False
NOITE=(('0','#c9624f'),('.12','#7a4460'),('.35','#23496a'),('1','#0b2338'))
def morros(y,a,b,cor,seed=0,x0=-60,x1=60):
    xs=np.linspace(x0,x1,120); obj('morro',[(x0,y,-5)]+[(x,y,a+b*(math.sin(x*.13+seed)+.45*math.sin(x*.31+seed*2)+.18*math.sin(x*.9+seed))) for x in xs]+[(x1,y,-5)],[tuple(range(122))],mat('mo',cor,1),False).visible_shadow=False
def chao(m,x=30,y0=-6,y1=60,amp=.0,z=0,n=120):
    V=[];F=[]
    for i in range(n+1):
        for j in range(n+1):
            X=-x+2*x*i/n; t=j/n; Y=y0+(y1-y0)*t*t; V.append((X*(.15+.85*t),Y,z+amp*(math.sin(X*(.15+.85*t)*.9+Y*.5)+.5*math.sin(X*.7-Y*1.3))))
    for i in range(n):
        for j in range(n): F.append((i*(n+1)+j,(i+1)*(n+1)+j,(i+1)*(n+1)+j+1,i*(n+1)+j+1))
    return obj('chao',V,F,m)
def sala(w,d,h,par,porta=None,y0=-3,teto=True,m2=None):
    """sala com abertura (x0,x1,z0,z1) na parede do fundo"""
    box(-w-.2,-w,y0,d,0,h,par,0); box(w,w+.2,y0,d,0,h,par,0)
    if teto: box(-w,w,y0,d,h,h+.15,m2 or par,0)
    if porta:
        a,b,c,e=porta; box(-w,a,d,d+.2,0,h,par,0); box(b,w,d,d+.2,0,h,par,0); box(a,b,d,d+.2,e,h,par,0)
        if c>0: box(a,b,d,d+.2,0,c,par,0)
        for x in(a-.1,b): box(x,x+.1,d-.07,d+.02,max(0,c-.1),e+.1,wood,.015)
        box(a-.1,b+.1,d-.07,d+.02,e,e+.1,wood,.015)
        if c>0: box(a-.15,b+.15,d-.12,d+.02,c-.1,c,wood,.015)
    else: box(-w,w,d,d+.2,0,h,par,0)
    for s in(-1,1): box(min(s*w,s*(w-.03)),max(s*w,s*(w-.03)),y0,d,0,.16,wood,.008)
def madeira(w,d,y0=-3): box(-w-1,w+1,y0-1,d+3,-.3,-.06,black,0); planks(-w,w,y0,d)
def azulejo(w,d,a,b,s=.5,y0=-3):
    box(-w-1,w+1,y0-1,d+3,-.3,-.06,black,0)
    for i in range(int(-w/s)-1,int(w/s)+1):
        for j in range(int(y0/s),int(d/s)+1): box(i*s+.004,i*s+s-.004,j*s+.004,j*s+s-.004,-.06,0,a if(i+j)%2 else b,.004)
def frio(p=(0,-2,3.8),e=180,t=(0,3,1),s=3): aim(light('AREA',p,e,'#3fc2d6',s),t)
def lados(e=150,x=2.3,y=2.5,z=3.9): light('AREA',(-x,y,z),e,'#2fa9c4',2,rot=(0,-.4,0)); light('AREA',(x,y,z),e,'#2fa9c4',2,rot=(0,.4,0))
def raio(e=11,ang=-74,g=4,cor='#ffa668'): light('SUN',(0,0,0),e,cor,.014,rot=(math.radians(ang),0,math.radians(g)))
def foco(p,t,e,cor='#ffd9b0',a=.5): s=aim(light('SPOT',p,e,cor),t); s.data.spot_size=a; s.data.spot_blend=.8; return s
def quente(p,e,cor='#ff9a5c',s=.08): return light('POINT',p,e,cor,s)
def fig(x,y,m,h=1,a='down',yaw=0,cab=None,saia=False,chapeu=None):
    X,Y,Z=body(x,y,m,h,a,yaw,saia); hair(X,Y,Z,cab or black)
    if chapeu: lathe([(0,.21),(.1,.2),(.118,.09),(.25,.07),(.26,.06),(0,.05)],chapeu,32,loc=(X,Y,Z),rot=(.06,0,yaw))
    return X,Y,Z
def casaco(x,y,m,h=1): lathe([(.3,.28),(.27,.6),(.21,1.0),(.215,1.25),(.2,1.42),(.08,1.5)],m,60,lambda a,z:.05*math.sin(7*a)*max(0,1-z),loc=(x,y,0),sy=.8,scale=(h,h,h))
def cama(x0,x1,y0,y1,col,alt=1.5):
    for x in(x0-.03,x1+.03):
        lathe([(.05,0),(.06,.05),(.04,.12),(.045,alt),(.075,alt+.06),(0,alt+.2)],wood,20,loc=(x,y1+.1,0)); lathe([(.05,0),(.04,.12),(.045,.7),(.075,.78),(0,.9)],wood,20,loc=(x,y0-.04,0))
    box(x0,x1,y1+.06,y1+.14,.5,alt,wood,.03); box(x0,x1,y0-.07,y0,.25,.6,wood,.02); box(x0,x1,y0,y1,.25,.62,white,.07)
    V=[];F=[];n=80
    for i in range(n+1):
        for j in range(n+1):
            x=x0-.12+(x1-x0+.24)*i/n; y=y0-.02+(y1-.75-y0)*j/n; e=max(0,x0+.03-x,x-x1+.03); V.append((x,y,.65-e*3+.014*math.sin(x*12+3*math.sin(y*2))*math.sin(y*6+x*3)))
    for i in range(n):
        for j in range(n): F.append((i*(n+1)+j,(i+1)*(n+1)+j,(i+1)*(n+1)+j+1,i*(n+1)+j+1))
    obj('colcha',V,F,col)
def almofada(x,y,z=.78,r=(.28,0,0),m=None): sdf(lambda P:(np.abs(P[...,0]/.4)**3.2+np.abs(P[...,1]/.25)**3.2+np.abs(P[...,2]/.12)**2.2-1)*.06,(-.48,-.32,-.2),(.48,.32,.2),.02,m or white,loc=(x,y,z),rot=r)
def vaso(x,y,z,s=1,m=None):
    lathe([(0,0),(.07*s,0),(.1*s,.1*s),(.05*s,.22*s),(.06*s,.28*s)],m or teal,30,loc=(x,y,z))
    for k in range(9): inst(random.choice([LY,R[0],R[1],R[2]]),(x+random.gauss(0,.07)*s,y+random.gauss(0,.06)*s,z+(.32+random.random()*.12)*s),(random.uniform(-.5,.5),random.uniform(-.6,.6),random.uniform(0,6)),s*1.2); inst(lf,(x,y,z+.27*s),(random.uniform(.2,.9),0,random.uniform(0,6.3)),s*1.4)
def nevoa(w,d,h,dens=.013,y0=-2.9): fog((-w+.05,y0,0),(w-.05,d-.1,h-.1),dens,'#e8e0dc',.45)
def fim(cam,alvo,fov=53): camera(cam,alvo,fov,960,1560); render(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]))

import sys; from lib import *
src=open('chapel.py').read()
reset(); world('#17505e',.10)
wood=mat('wd','#4a1a18',.2,bump=.08,scale=7,var=.45,coat=.7); gold=mat('gd','#d99a55',.25,1); wax=mat('wx','#fbe8cf',.5,sss=.4); steel=mat('sl','#cfdcdf',.18,1)
flame=mat('fl','#ff9a3c',1,emit=26); ivory=mat('iv','#fff0dc',.6,sss=.3); coral=mat('co','#f0705a',.6,sss=.3); ox=mat('ox','#8e2333',.6,sss=.2); leaf=mat('lf','#1f5a4a',.5); black=mat('bk','#120f18',.5)
wall=mat('wa','#1c6472',.85); vel=mat('ve','#0d3a45',.95,bump=.3,scale=30,var=.3)
def grab(a,b):
    i=src.index(a); return src[i:src.index(b,i)]
exec(grab("def tube(","for d,r in(")); exec(grab("def rose(m)","for i in range(150)")); exec(grab("pet=[","for i in range(130)")); exec(grab("fp=[(0,0)","candelabra(-.86"))
box(-3,3,-1.5,1.35,-.2,0,wood,.03); 
V=[];F=[]
for i in range(400):
    x=-3+6*i/399
    for j in range(12): z=-1+6*j/11; V.append((x,2.3+.13*math.sin(x*11+.5*math.sin(x*3))+.05*math.sin(x*27+z*.3),z))
for i in range(399):
    for j in range(11): F.append((i*12+j,(i+1)*12+j,(i+1)*12+j+1,i*12+j+1))
obj('curt',V,F,wall)
# velvet runner
n=60; V=[];F=[]
for i in range(n+1):
    for j in range(n+1):
        x=-.95+1.9*i/n; y=-1.55+2.75*j/n; V.append((x+.03*math.sin(y*5),y,.006+.012*(math.sin(x*7+y*3)*math.sin(y*4-x*2)+1)))
for i in range(n):
    for j in range(n): F.append((i*(n+1)+j,(i+1)*(n+1)+j,(i+1)*(n+1)+j+1,i*(n+1)+j+1))
obj('vel',V,F,vel)
# card
cm=bpy.data.materials.new('card'); cm.use_nodes=True; N=cm.node_tree.nodes;L=cm.node_tree.links;b=N['Principled BSDF']
im=N.new('ShaderNodeTexImage'); im.image=bpy.data.images.load('back.png'); L.new(im.outputs['Color'],b.inputs['Base Color'])
sp=N.new('ShaderNodeSeparateColor'); L.new(im.outputs['Color'],sp.inputs[0]); r=N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.2; r.color_ramp.elements[1].position=.5; L.new(sp.outputs[0],r.inputs[0]); L.new(r.outputs[0],b.inputs['Metallic']); b.inputs['Roughness'].default_value=.3
edge=mat('ed','#e9d2b0',.7)
CW,CH=.62,.93
def cardmesh():
    rad=.035; pts=[]
    for cx,cy,a0 in((CW/2-rad,CH/2-rad,0),(-CW/2+rad,CH/2-rad,90),(-CW/2+rad,-CH/2+rad,180),(CW/2-rad,-CH/2+rad,270)):
        for k in range(7): a=math.radians(a0+15*k); pts.append((cx+rad*math.cos(a),cy+rad*math.sin(a)))
    m=len(pts); v=[(x,y,.004) for x,y in pts]+[(x,y,-.004) for x,y in pts]; f=[tuple(range(m)),tuple(range(m,2*m))[::-1]]+[(i,m+i,m+(i+1)%m,(i+1)%m) for i in range(m)]
    o=obj('card',v,f,cm,False,loc=(0,-60,0)); o.data.materials.append(edge)
    for i,pl in enumerate(o.data.polygons): pl.material_index=0 if i==0 else 1
    uv=o.data.uv_layers.new()
    for lp in o.data.loops:
        x,y,_=o.data.vertices[lp.vertex_index].co; uv.data[lp.index].uv=(x/CW+.5,y/CH+.5)
    return o
C=cardmesh(); tl=math.radians(78)
# standing fan
from mathutils import Matrix
for k,(a,dy) in enumerate(((-24,.09),(-9,.045),(7,0))):
    M=Matrix.Translation((.02,.35+dy,.03))@Matrix.Rotation(tl,4,'X')@Matrix.Rotation(math.radians(-a),4,'Z')@Matrix.Translation((0,CH/2+.03,0)); o=inst(C,(0,0,0)); o.matrix_world=M
# deck
for i in range(26): inst(C,(-.52+random.uniform(-.006,.006),-.32+random.uniform(-.006,.006),.03+i*.0085),(0,0,.42+random.uniform(-.02,.02)),.62)
for x,y,a,z in((.33,-.42,-.5,.034),(.52,-.22,-1.15,.045),(.12,-.62,.2,.052)): inst(C,(x,y,z),(0,0,a),.62)
# handcuffs
def cuff(x,y,a):
    c,s=math.cos(a),math.sin(a)
    for z,r in((.045,.012),(.068,.012)): tube([(x+.105*math.cos(t),y+.09*math.sin(t),z+.015*math.sin(t+a)) for t in np.linspace(0,6.2,50)],r,steel,close=True)
    box(-.05,.05,-.028,.028,-.022,.022,steel,.012,loc=(x+.118*c,y+.1*s,.058),rot=(0,0,a+1.57))
cuff(.13,-.36,0.1); cuff(.5,-.52,2.6)
for i in range(9):
    t=i/8; x=.25+.14*t; y=-.35-.12*t+.05*math.sin(t*3.1); d=math.atan2(-.12,.14); u=(math.cos(d),math.sin(d)); 
    tube([(x+u[0]*.02*math.cos(a)-u[1]*(0 if i%2 else .012)*math.sin(a),y+u[1]*.02*math.cos(a)+u[0]*(0 if i%2 else .012)*math.sin(a),.062+(.012 if i%2 else 0)*math.sin(a)) for a in np.linspace(0,6.1,16)],.0045,steel,close=True)
# candles
for x,y,h,r in((-.62,.42,.62,.05),(-.82,.22,.36,.055),(-.47,.62,.42,.045),(.72,.45,.5,.05),(.88,.2,.27,.055),(.56,.66,.72,.042),(-.98,.5,.5,.045),(1.0,.55,.42,.04)):
    candle(x,y,.0,h,r,L=5)
    lathe([(r*1.7,.0),(r*1.75,.012),(r*1.15,.03),(r,.05)],wax,30,lambda a,z:.13*math.sin(5*a+x*7),loc=(x,y,.008))
# flowers
def bunch(cx,cy,n,sx,sy,z0,h):
    for i in range(n):
        x=random.gauss(0,.45)*sx;y=random.gauss(0,.45)*sy;z=z0+h*math.exp(-(x/sx)**2*2-(y/sy)**2*2); nn=(random.uniform(-.1,.8),x/sx*.8,random.uniform(0,6.3)); k=random.random()
        inst(LY if k<.4 else random.choice(R),(cx+x,cy+y,z),nn,random.uniform(1.1,1.6))
        for _ in range(2): inst(lf,(cx+x+random.uniform(-.08,.08),cy+y+random.uniform(-.08,.08),z-.03),(random.uniform(-.2,.6),random.uniform(-.4,.4),random.uniform(0,6.3)),random.uniform(1.3,1.9))
bunch(-.62,.12,22,.3,.16,.03,.1); bunch(.66,.12,24,.3,.16,.03,.1)
for i in range(46): inst(random.choice(pet),(random.gauss(0,.5),random.uniform(-.95,.2),.04),(random.uniform(-.2,.2),0,random.uniform(0,6.3)),random.uniform(.8,1.3))
# tipped wine glass + spill
gl=mat('gl','#ffffff',.02); gl.node_tree.nodes['Principled BSDF'].inputs['Transmission Weight'].default_value=1
wine=mat('wi','#5a0616',.04,coat=1)
lathe([(0,0),(.09,.004),(.085,.012),(.012,.03),(.009,.2),(.02,.225),(.085,.29),(.1,.36),(.082,.45),(.079,.45),(.096,.36),(.081,.292),(0,.235)],gl,50,loc=(-.18,-.84,.115),rot=(0,1.42,.35))
pts=[(.34*(1+.18*math.sin(3*a+1)+.1*math.sin(5*a))*math.cos(a),.13*(1+.22*math.sin(2*a)+.12*math.sin(7*a))*math.sin(a)) for a in np.linspace(0,6.283,90,endpoint=False)]
prism([(x+.48,y-.82) for x,y in pts],.02,.040,wine,.006)
# pocket watch
wx,wy=-.36,-.78
lathe([(0,.0),(.1,.0),(.115,.015),(.115,.03),(.1,.04),(.096,.034),(0,.034)],gold,50,loc=(wx,wy,.03),rot=(.05,.05,0)); lathe([(0,.036),(.094,.036)],ivory,50,loc=(wx,wy,.032),rot=(.05,.05,0))
for a,l_ in((.9,.07),(2.7,.05)): tube([(wx,wy,.072),(wx+l_*math.cos(a),wy+l_*math.sin(a),.072)],.004,black)
for k in range(12): a=k*math.pi/6; tube([(wx+.076*math.cos(a),wy+.076*math.sin(a),.071),(wx+.088*math.cos(a),wy+.088*math.sin(a),.071)],.003,black)
tube([(wx-.13-.05*i-.0,wy+.09+.05*math.sin(i*.9),.04) for i in range(12)],.007,gold)
# light
light('AREA',(-2.4,.6,3.2),130,'#ff8f68',1.2,rot=(math.radians(8),math.radians(-42),0)); light('AREA',(1.8,-2.2,2.8),75,'#3fc2d6',2,rot=(math.radians(48),0,math.radians(38)))
light('AREA',(-.3,-1.9,1.7),26,'#ffe0c8',.7,rot=(math.radians(60),0,-.1)); light('AREA',(0,2.0,1.4),60,'#ff7f66',1.4,rot=(math.radians(-90),0,0)).rotation_euler=(math.radians(90),0,0)
fog((-3,-1.4,0),(3,2.0,4),.012,'#cfe6ea',.3)
camera((0,-3.3,1.75),(0,.1,.60),42,960,2078)
render(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]))

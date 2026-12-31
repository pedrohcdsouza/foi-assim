from kit import *
world('#d98a78',.28); ceu(sol=(1.5,7.5,3.2),emit=1.25); morros(55,2.6,1.3,'#7c4a5c',1); morros(48,1.2,1.0,'#5b3c50',3)
gr=mat('gr','#3f6a4c',.95,bump=.6,scale=9,var=.35); chao(gr,40,-6,50,.03); planks(-3.2,3.2,-3,9.5,.32,1.6)
# noiva de costas
bw=mat('bw','#fff4e6',.7,sss=.15); lace=bpy.data.materials.new('rd'); lace.use_nodes=True; b=lace.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=hexc('#fff6ea'); b.inputs['Alpha'].default_value=.42
FY=2.5
lathe([(.95,.0),(.86,.06),(.66,.35),(.45,.7),(.24,.98),(.15,1.08),(.17,1.2),(.185,1.3),(.1,1.42),(.055,1.47),(.05,1.55)],bw,160,lambda a,z:(.07*math.sin(15*a)+.03*math.sin(31*a))*max(0,1-z),loc=(0,FY,0),sy=.95)
lathe([(1.0,0),(.8,.05),(.35,.12),(0,.14)],bw,120,lambda a,z:.06*math.sin(17*a),loc=(0,FY-.75,0),sx=.95,sy=1.1)
for s in(-1,1): sdf(lambda P:smin(cap(P,(s*.18,0,1.34),(s*.3,.04,1.62),.05,.042),cap(P,(s*.3,.04,1.62),(s*.13,.06,1.95),.042,.03),ell(P,(s*.12,.06,2.0),(.035,.03,.05)),k=.03),(-.45,-.15,1.2),(.45,.2,2.1),.013,skin,loc=(0,FY,0))
sdf(lambda P:ell(P,(0,0,0),(.09,.105,.12)),(-.14,-.16,-.16),(.14,.16,.16),.012,skin,loc=(0,FY,1.62),rot=(-.35,0,0)); sdf(lambda P:smin(ell(P,(0,-.02,.03),(.105,.115,.115)),ell(P,(0,-.12,-.02),(.075,.06,.075)),k=.03),(-.16,-.24,-.16),(.16,.14,.18),.012,mat('hn','#5b2f1e',.6),loc=(0,FY,1.63),rot=(-.35,0,0))
lathe([(.05,1.72),(.13,1.6),(.2,1.3),(.32,.9),(.5,.4),(.72,.06)],lace,120,lambda a,z:.08*math.sin(11*a),loc=(0,FY-.22,0),sy=.6)
for k in range(9): a=k*.7; inst(R[2],(.11*math.cos(a),FY-.02+.1*math.sin(a),1.74),(0,0,a),.55)
# buque no ar
def rosa(n,cx,cy,cz):
    for i in range(n): u=np.random.normal(size=3);u/=np.linalg.norm(u); inst(random.choice([R[0],R[1],R[2],R[2],LY]),(cx+.17*u[0],cy+.17*u[1],cz+.15*u[2]+.03),(math.acos(max(-1,min(1,u[2]))),0,math.atan2(u[1],u[0])+math.pi/2),1.15)
rosa(34,.1,4.1,3.15); 
for k in range(6): tube([(.1+random.uniform(-.05,.05),4.1,3.0),(.02+k*.02,4.05,2.7)],.012,leaf)
# convidadas
cs=[coral,teal,red,gold,mat('lil','#7a5a86',.7),mat('azc','#5b8fa0',.7),mat('ros','#d98a86',.7)]
for i,(x,y) in enumerate(((-1.35,6.3),(-.8,6.0),(-.25,6.4),(.35,6.1),(.9,6.4),(1.45,6.1),(-1.05,7.2),(0.05,7.3),(1.1,7.2))): fig(x,y,cs[i%7],random.uniform(.93,1.02),'up',math.pi+random.uniform(-.2,.2),random.choice([black,pew,mat('lo','#b98a55',.6)]),True)
# postes com luzes
for sx in(-1,1):
    for y in(3.6,8.6): lathe([(.05,0),(.04,3.6),(0,3.65)],wood,14,loc=(sx*2.35,y,0)); vaso(sx*2.35,y-.1,0,1.5,gold)
def fio(a,b,q=.55,n=13):
    a=np.array(a);b=np.array(b); P=[a+(b-a)*t-np.array([0,0,q*4*t*(1-t)]) for t in np.linspace(0,1,40)]; tube(P,.007,black)
    for t in np.linspace(.04,.96,n): p=a+(b-a)*t-np.array([0,0,q*4*t*(1-t)]); lathe([(0,0),(.035,-.04),(.03,-.09),(0,-.11)],warmm,10,loc=tuple(p))
fio((-2.35,3.6,3.55),(2.35,8.6,3.55)); fio((2.35,3.6,3.55),(-2.35,8.6,3.55)); fio((-2.35,8.6,3.55),(2.35,8.6,3.55)); fio((-2.35,3.6,3.55),(-2.35,8.6,3.55),.4); fio((2.35,3.6,3.55),(2.35,8.6,3.55),.4)
for i in range(170): inst(random.choice(pet),(random.uniform(-2.6,2.6),random.uniform(-.5,6),.01),(0,0,random.uniform(0,6)),random.uniform(.8,1.6))
for i in range(60): inst(random.choice(pet),(random.uniform(-2,2),random.uniform(2.5,6),random.uniform(1.5,3.6)),tuple(random.uniform(0,6) for _ in range(3)),random.uniform(.8,1.4))
raio(7,-79,-3); frio((0,-2.5,4.5),420,(0,3,1.2),3); aim(light('AREA',(-4,3,5),300,'#3fb4c8',3),(0,4,1)); aim(light('AREA',(4,3,5),300,'#ff9a78',3),(0,4,1)); quente((0,5,3),40)
fog((-8,-3,0),(8,30,9),.006,'#ffd9c0',.5); fim((0,-2.0,1.75),(0,5,1.95),54)

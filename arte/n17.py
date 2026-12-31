from kit import *
world('#17505e',.13); par=mat('pa','#1f5964',.6,bump=.2,scale=6,var=.25); mar=mat('ma','#d8c4a8',.12,var=.25,scale=3); marb=mat('mb','#17424c',.12,var=.3,scale=3); lat=mat('lat','#c98f4e',.28,1,bump=.05,scale=30)
azulejo(3,5.2,mar,marb,.6); sala(3,5.2,4.4,par,(-1.05,1.05,0,2.85))
# cabine
cab=mat('cb','#7a3a30',.35,bump=.08,scale=8,var=.3,coat=.5); box(-1.05,1.05,7.1,7.2,0,3,cab,.01); box(-1.15,-1.05,5.4,7.2,0,3,cab,0); box(1.05,1.15,5.4,7.2,0,3,cab,0); box(-1.1,1.1,5.4,7.2,2.95,3.05,lat,.01)
for x in(-.7,0,.7): box(x-.3,x+.3,7.06,7.1,.3,1.25,cab,.03); box(x-.3,x+.3,7.06,7.1,1.45,2.7,mat('es%d'%int(x*10),'#c8a27a',.12,1),.02)
tube([(-1.0,7.0,1.35),(1.0,7.0,1.35)],.03,lat); lathe([(0,2.94),(.42,2.93),(.45,2.86),(0,2.84)],warmm,50,loc=(0,6.3,0)); quente((0,6.3,2.6),75,'#ffc078',.25)
# portas de grade pantografica meio abertas
def grade(x0,x1,n_=5):
    w=(x1-x0)/n_
    for k in range(n_+1): tube([(x0+k*w,5.32,.03),(x0+k*w,5.32,2.82)],.016,lat)
    for k in range(n_):
        for r_ in range(9): z=.1+r_*.3; tube([(x0+k*w,5.31,z),(x0+(k+1)*w,5.31,z+.3)],.008,lat); tube([(x0+(k+1)*w,5.33,z),(x0+k*w,5.33,z+.3)],.008,lat)
grade(-1.03,-.5,4); grade(.5,1.03,4)
# moldura art deco e mostrador dos andares
for d in(0,.13,.26): 
    for s in(-1,1): box(min(s*(1.1+d),s*(1.17+d)),max(s*(1.1+d),s*(1.17+d)),5.08-d*.2,5.2,0,3.0+d,lat,.01)
    box(-1.17-d,1.17+d,5.08-d*.2,5.2,2.95+d,3.02+d,lat,.01)
CZ=3.3; box(-.95,.95,5.1,5.19,3.28,3.32,lat,0)
obj('meio',[(0,5.12,CZ)]+[(.72*math.cos(a),5.12,CZ+.72*math.sin(a)) for a in np.linspace(0,math.pi,40)],[tuple(range(41))],ivory,False); tube([(.74*math.cos(a),5.1,CZ+.74*math.sin(a)) for a in np.linspace(0,math.pi,40)],.035,lat); tube([(-.76,5.1,CZ),(.76,5.1,CZ)],.03,lat)
for k in range(9): a=math.pi*k/8; tube([(.56*math.cos(a),5.1,CZ+.56*math.sin(a)),(.67*math.cos(a),5.1,CZ+.67*math.sin(a))],.012,black)
a=math.pi*.56; tube([(0,5.08,CZ),(.55*math.cos(a),5.08,CZ+.55*math.sin(a))],.016,red); lathe([(0,0),(.06,0),(0,.04)],lat,20,loc=(0,5.1,CZ),rot=(math.pi/2,0,0))
# homem preso, de costas para nos, apertando botao; presente e chapeu de festa
X,Y,Z=fig(-.05,6.25,dark,1.05,'down',math.pi,black); sdf(lambda P:smin(cap(P,(.2,0,1.4),(.45,-.1,1.55),.062,.05),cap(P,(.45,-.1,1.55),(.55,-.35,1.72),.048,.036),k=.03),(.05,-.5,1.2),(.7,.2,1.9),.014,dark,loc=(-.05,6.25,0))
lathe([(.1,.09),(0,.38)],red,30,loc=(X,Y,Z)); lathe([(0,.36),(.03,.38),(0,.42)],gold,12,loc=(X,Y,Z))
box(-.62,-.32,5.95,6.25,0,.3,teal,.015); box(-.49,-.45,5.94,6.26,-.0,.31,gold,.003); box(-.63,-.31,6.08,6.12,0,.31,gold,.003)
# painel de botoes, vasos, luminarias
box(1.5,1.75,5.12,5.2,1.1,1.6,lat,.02); lathe([(0,0),(.05,.0),(.04,.02),(0,.03)],warmm,20,loc=(1.62,5.12,1.45),rot=(math.pi/2,0,0)); lathe([(0,0),(.05,.0),(.04,.02),(0,.03)],ivory,20,loc=(1.62,5.12,1.25),rot=(math.pi/2,0,0))
for s in(-1,1):
    vaso(s*2.2,4.6,0,2.6,lat); box(s*2.2-.12,s*2.2+.12,5.1,5.2,2.1,2.3,lat,.02); lathe([(.05,2.3),(.2,2.62),(.18,2.62),(.03,2.34)],lat,30,loc=(s*2.2,4.98,0)); quente((s*2.2,4.95,2.62),24,'#ffb468')
for i in range(26): inst(random.choice(pet),(random.uniform(-1.8,1.8),random.uniform(.3,4.8),.01),(0,0,random.uniform(0,6)),1.1)
for (x,y,m) in((-.7,1.6,coral),(.75,2.3,gold)): tube([(x+.12*math.cos(t*2.4)+t*.1,y+.12*math.sin(t*2.4),.025) for t in np.linspace(0,12,110)],.007,m)
sdf(lambda P:ell(P,(0,0,0),(.19,.19,.23)),(-.25,-.25,-.3),(.25,.25,.3),.02,red,loc=(-1.75,2.9,.25)); tube([(-1.75,2.9,.02),(-1.6,2.6,.01),(-1.45,2.7,.01)],.006,ivory)
foco((0,6.4,2.7),(0,2.5,0),900,'#ffbf80',.9); frio(e=260); lados(190,2.4,2.3,4.1); nevoa(3,5.2,4.4,.012); fim((0,-2.0,1.8),(0,5,1.72),53)

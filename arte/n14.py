from kit import *
world('#e09a7a',.35); ceu((('0','#ffe0a8'),('.2','#ffa468'),('.45','#e06a5c'),('.8','#6a5068'),('1','#1d4a5a')),70,48,1.3,sol=(-1.5,11,4.6))
ar=mat('ar','#d98b58',.95,bump=.25,scale=30,var=.15); rc=mat('rc','#8a4438',.95,bump=.6,scale=4,var=.3)
V=[];F=[];n=200
def dz(x,y): return .9*math.sin(x*.16+y*.11)*min(1,max(0,(y-6)/12))+1.7*max(0,math.sin(x*.07-y*.09+1.3))**2*min(1,max(0,(y-12)/18))+.018*math.sin(y*9+2.2*math.sin(x*1.1))
for i in range(n+1):
    for j in range(n+1): t=j/n; y=-4+70*t**2.3; x=(-1+2*i/n)*(5+y*.8+3); V.append((x,y,dz(x,y)))
for i in range(n):
    for j in range(n): F.append((i*(n+1)+j,(i+1)*(n+1)+j,(i+1)*(n+1)+j+1,i*(n+1)+j+1))
obj('areia',V,F,ar)
for x,y,w,h in((-20,58,9,11),(17,60,7,8),(28,62,8,13)):
    sdf(lambda P:np.maximum(np.abs(P[...,0])*.0+np.sqrt((P[...,0]/w)**2+(P[...,1]/5)**2)*w-w*(.75-.03*P[...,2]+.05*np.sin(P[...,2]*1.7)),np.abs(P[...,2])-h),(-w-1,-6,-h-1),(w+1,6,h+1),.6,rc,loc=(x,y,0)).visible_shadow=False
# arvore seca
tr=mat('tr','#3a2420',.9,bump=.5,scale=14)
def galho(p,d,l,r,n_):
    p=np.array(p,float);d=np.array(d,float);d/=np.linalg.norm(d); P=[p]
    for k in range(5): d=d+np.array([random.gauss(0,.13),random.gauss(0,.13),random.gauss(.03,.08)]);d/=np.linalg.norm(d);P.append(P[-1]+d*l/5)
    tube([tuple(q) for q in P],r,tr,8)
    if n_: 
        for q in range(3): v=d+np.array([random.gauss(0,.75),random.gauss(0,.5),random.gauss(.15,.4)]); galho(P[-1-q%2],v,l*.66,r*.6,n_-1)
random.seed(12); galho((1.25,6.4,-.1),(-.12,0,1),1.8,.11,4)
# homem deitado contra a arvore, chapeu no rosto
sdf(lambda P:smin(ell(P,(0,0,.42),(.21,.15,.3)),cap(P,(-.17,0,.6),(.17,0,.6),.07),cap(P,(-.1,-.05,.14),(-.22,-.62,.3),.09,.07),cap(P,(-.22,-.62,.3),(-.26,-1.05,.07),.065,.05),cap(P,(.1,-.05,.14),(.16,-.75,.12),.09,.065),cap(P,(.16,-.75,.12),(.2,-1.25,.07),.065,.05),cap(P,(-.23,0,.58),(-.42,-.2,.2),.055,.045),cap(P,(-.42,-.2,.2),(-.5,-.5,.06),.045,.035),cap(P,(.23,0,.58),(.36,-.15,.25),.055,.045),cap(P,(.36,-.15,.25),(.12,-.32,.3),.045,.035),k=.05),(-.65,-1.4,-.05),(.55,.3,.8),.018,dark,loc=(.95,6.1,0))
sdf(lambda P:ell(P,(0,0,0),(.09,.11,.125)),(-.14,-.16,-.17),(.14,.16,.17),.013,skin,loc=(.95,6.0,.84),rot=(.45,.15,0)); lathe([(0,.2),(.1,.19),(.115,.09),(.25,.06),(.26,.05),(0,.05)],pew,40,loc=(.95,5.93,.84),rot=(.95,.1,0))
# doze garrafas em pe, em primeiro plano, contra a luz
ag=mat('ag','#8fd0d8',.02); ag.node_tree.nodes['Principled BSDF'].inputs['Transmission Weight'].default_value=.95; ag.node_tree.nodes['Principled BSDF'].inputs['IOR'].default_value=1.2
box(-1.2,.75,2.15,2.85,0,.3,wood,.02)
for k in range(5): box(-1.22,.77,2.12,2.16,.02+k*.06,.065+k*.06,pew,.005)
for i in range(12): x=-1.0+(i%6)*.31+(.1 if i>5 else 0); y=2.32 if i<6 else 2.62; lathe([(0,0),(.075,.0),(.08,.02),(.08,.26),(.03,.36),(.028,.43),(0,.43)],ag,30,loc=(x,y,.3)); lathe([(0,.43),(.033,.43),(.033,.47),(0,.47)],pew,20,loc=(x,y,.3))
for x,y,h in((-2.6,9,1.7),(3.6,13,2.3),(-5.5,17,2.6)):
    sdf(lambda P:smin(cap(P,(0,0,0),(0,0,h),.17),cap(P,(0,0,h*.45),(.45,0,h*.5),.1),cap(P,(.45,0,h*.5),(.47,0,h*.8),.1),cap(P,(0,0,h*.6),(-.4,0,h*.63),.09),cap(P,(-.4,0,h*.63),(-.42,0,h*.95),.09),k=.08),(-.7,-.3,-.2),(.7,.3,h+.3),.04,leaf,loc=(x,y,dz(x,y)))
for i in range(5): t=i/4; tube([(-3+i*1.6+.3*q,22+i,8.5+.6*math.sin(i)+.12*math.sin(abs(q)*2.5)) for q in np.linspace(-1,1,13)],.03,black)
for k in range(9): sdf(lambda P:ell(P,(0,0,0),(.05,.12,.02)),(-.08,-.16,-.04),(.08,.16,.04),.02,mat('pg','#a8603c',1),loc=(-.9+.18*(k%2)+k*.1,3.6+k*.33,.0))
raio(9,-73,-3); frio((0,-3,5),420,(0,3,.6),3); aim(light('AREA',(-5,3,5),350,'#3fb4c8',3),(0,4,.6))
fog((-14,-3.5,0),(14,40,10),.0035,'#ffd9c0',.5); fim((-.1,-1.6,1.75),(0,6,1.75),53)

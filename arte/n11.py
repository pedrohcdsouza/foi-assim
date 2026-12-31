from kit import *
world('#123f52',.16); ceu((('0','#c9624f'),('.1','#6a4058'),('.3','#1d4160'),('1','#081c2e')),50,38,.9,lua=(-3.2,17,2.0),estrelas=60)
tj=[mat('t%d'%i,c,.92,bump=.7,scale=20,var=.35) for i,c in enumerate(('#6d3a35','#5a3336','#234c57'))]; pav=mat('pv','#24404a',.16,bump=.45,scale=14,var=.4); lit=mat('li','#ffb869',1,emit=3)
chao(pav,14,-6,45,.01)
for s in(-1,1):
    y=-3
    for k in range(5):
        l=random.uniform(3.2,4.6); w=random.uniform(2.15,2.55); h=random.uniform(6,9.5); box(min(s*w,s*7),max(s*w,s*7),y,y+l,0,h,tj[k%3],.03)
        for z in np.arange(2.3,h-1,2.1):
            for yy in np.arange(y+.8,y+l-.6,1.5): xx=s*(w-.02); box(min(xx,xx+s*.06),max(xx,xx+s*.06),yy-.35,yy+.35,z,z+1.0,lit if random.random()<.32 else black,0); box(min(s*(w-.1),s*w),max(s*(w-.1),s*w),yy-.45,yy+.45,z-.1,z,tj[0],.01)
        y+=l
    tube([(s*2.1,.5,0),(s*2.1,.5,7)],.06,teal)
# escada de incendio
for f in range(3):
    z=2.6+f*2.1; box(1.35,2.25,3.4,5.6,z,z+.05,black,.01)
    for t in range(12): tube([(1.36,3.4+t*.2,z),(1.36,3.4+t*.2,z+.75)],.012,black)
    tube([(1.36,3.4,z+.75),(1.36,5.6,z+.75)],.02,black); 
    for q in range(8): box(1.5,2.1,3.6+q*.23,3.8+q*.23,z-2.1+q*.27,z-2.07+q*.27,black,0) if f else None
# varais
for y,z in((6,4.6),(8.5,5.8)):
    P=[(-2.2+4.4*t,y,z-.35*(4*t*(1-t))) for t in np.linspace(0,1,30)]; tube(P,.01,black)
    for k in range(4,26,4): x,yy,zz=P[k]; box(x-.24,x+.24,yy-.01,yy+.01,zz-random.uniform(.45,.8),zz,random.choice([ivory,red,teal,gold]),.01)
# policiais com lanternas, de costas
def pol(x,y,yw,alvo):
    X,Y,Z=fig(x,y,navy,1.04,'down',yw); lathe([(.112,.045),(.115,.1),(.175,.15),(.178,.17),(.1,.19),(0,.195)],navy,40,loc=(X,Y,Z)); lathe([(.118,.05),(.12,.08)],gold,40,loc=(X,Y,Z)); lathe([(.19,.93),(.192,.99)],black,40,loc=(x,y,0),sy=.75)
    c,s=math.cos(yw),math.sin(yw); hx,hy=x+.27*c-.1*s,y+.27*s+.1*c+.02; h=(hx,hy,.98); d=Vector(alvo)-Vector(h); d.normalize(); tube([h,tuple(Vector(h)+d*.24)],.035,black); f=tuple(Vector(h)+d*.26); lathe([(0,0),(.034,.0),(0,.01)],warmm,16,loc=f,rot=tuple(d.to_track_quat('Z','Y').to_euler())); q=foco(f,alvo,900,'#ffe2ae',.42); q.data.spot_blend=.35; q.data.shadow_soft_size=.02
pol(-.75,3.3,.18,(-1.6,11,1.2)); pol(.55,4.3,-.12,(.9,14,2.0)); pol(-.1,7.2,.05,(-.2,20,1.0))
# poste ao fundo
lathe([(.08,0),(.05,4.2)],black,16,loc=(1.5,11.5,0)); tube([(1.5,11.5,4.2),(.9,11.5,4.45)],.035,black); lathe([(0,0),(.16,.02),(.08,.14)],warmm,20,loc=(.85,11.5,4.28)); quente((.85,11.4,4.1),600,'#ffac62')
# gato no muro, jornais, caixotes
for x,y,a in((-1.7,1.6,.2),(-1.35,1.75,-.3),(-1.6,1.68,.1)): z=0 if a!=.1 else .42; box(-.24,.24,-.2,.2,0,.4,wood,.02,loc=(x,y,z),rot=(0,0,a))
sdf(lambda P:smin(ell(P,(0,0,.16),(.1,.17,.14)),ell(P,(0,-.13,.36),(.075,.075,.07)),cap(P,(-.04,-.13,.4),(-.055,-.13,.47),.025,.006),cap(P,(.04,-.13,.4),(.055,-.13,.47),.025,.006),cap(P,(0,.15,.05),(.18,.2,.03),.022),k=.04),(-.2,-.25,-.02),(.25,.3,.5),.012,black,loc=(-1.6,1.68,.83),rot=(0,0,.5))
for i in range(7): obj('jor',[(0,0,.01),(.3,.02,.02),(.29,.4,.012),(.01,.41,.03)],[(0,1,2,3)],ivory,False,(random.uniform(-1.2,1.3),random.uniform(.2,2.6),.01),(0,0,random.uniform(0,6)))
frio((0,-3,6),420,(0,5,1),4); aim(light('AREA',(-3,30,16),5000,'#8fc8f0',3),(0,5,0)); quente((0,16,2.2),500,'#ff8a50',.4)
fog((-2.1,-3,0),(2.1,30,9),.02,'#cfe0e8',.5); fim((0,-2.6,1.75),(0,6,2.15),54)

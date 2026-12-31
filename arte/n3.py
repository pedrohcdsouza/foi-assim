from kit import *
world('#1c5a6c',.25); ceu(NOITE,40,34,1.0,lua=(-7.5,21,2.0),estrelas=140)
tij=mat('ti','#7d3f38',.9,bump=.5,scale=18,var=.3); pd=mat('pd','#c2a184',.8,bump=.2,scale=8,var=.15); cal=mat('cl','#2c4750',.35,bump=.4,scale=16,var=.3); esc=mat('es','#0f1d26',.3)
box(-3.1,3.1,9,14,0,11.6,tij,.03); box(-3.3,3.3,8.75,14,11.6,12.0,pd,.05); box(-3.15,3.15,8.9,9.05,2.95,3.2,pd,.03)
lit=[mat('l%d'%i,c,1,emit=e) for i,(c,e) in enumerate((('#ffb869',2.6),('#ff9d5a',2.0),('#ffd08a',2.2)))]
for f in range(3):
    for k in range(3):
        x=-2+k*2; z=3.75+f*2.55; esc_=(f==1 and k==1)
        box(x-.55,x+.55,8.93,9.02,z,z+1.6,esc if esc_ else random.choice(lit),0); 
        for a in(x-.62,x-.03,x+.55): box(a,a+.07,8.86,9.0,z,z+1.6,pd,.01)
        for a in(z-.1,z+.78,z+1.6): box(x-.68,x+.68,8.84,9.0,a,a+.08,pd,.01)
        if esc_: 
            for q in(-1,1): curtain(x+q*.38-.16,x+q*.38+.16,8.9,z+.02,z+1.55,white,30,.02)
        else:
            if (f+k)%2: person(x+random.uniform(-.2,.2),9.4,z+.1,dark,0,0,math.pi)
        box(x-.7,x+.7,8.35,8.9,z-.22,z-.14,pd,.01)
        for t in range(9): tube([(x-.68+t*.17,8.37,z-.14),(x-.68+t*.17,8.37,z+.42)],.012,black)
        tube([(x-.7,8.37,z+.42),(x+.7,8.37,z+.42)],.02,black)
        if not esc_: vaso(x+.45,8.6,z-.14,.8,rust if False else red)
# terreo fechado
for a,b in((-2.8,-.9),(.9,2.8)):
    for t in range(12): box(a,b,8.93,8.98,.1+t*.2,.28+t*.2,teal,.02)
    box(a-.1,b+.1,8.88,9.0,2.5,2.62,pd,.02)
box(-.55,.55,8.9,9.0,.1,2.3,wood,.03); box(-.75,.75,8.4,9,0,.12,pd,.02); lathe([(0,0),(.09,.03),(.07,.14),(0,.16)],warmm,20,loc=(0,8.8,2.55)); quente((0,8.6,2.5),30)
box(-9,-3.12,9.6,14,0,8.4,cal,.03); box(3.12,9,9.4,14,0,9.4,cal,.03)
for x,z in((-4.3,5.6),(-4.3,3.2),(4.4,6.6),(4.4,3.6),(5.6,5)): box(x-.35,x+.35,9.3,9.42,z,z+1.0,random.choice(lit),0)
# calcada, rua molhada, postes, carro, gato
chao(cal,14,-6,30,.012); box(-9,9,7.6,9,0,.1,pd,.03)
for sx in(-1,1):
    X=sx*1.95; Y=4.6; lathe([(.14,0),(.15,.1),(.07,.2),(.05,.5),(.04,3.5)],black,20,loc=(X,Y,0)); tube([(X,Y,3.5),(X-sx*.1,Y,3.75),(X-sx*.35,Y,3.8)],.03,black); lathe([(0,.0),(.13,.05),(.1,.32),(0,.4)],warmm,24,loc=(X-sx*.38,Y,3.38)); lathe([(.17,.0),(.02,.12)],black,24,loc=(X-sx*.38,Y,3.76)); quente((X-sx*.38,Y,3.35),160,'#ffac62')
sdf(lambda P:smin(ell(P,(0,0,.16),(.1,.19,.13)),ell(P,(0,-.17,.34),(.075,.075,.07)),cap(P,(-.04,-.17,.38),(-.055,-.17,.45),.025,.006),cap(P,(.04,-.17,.38),(.055,-.17,.45),.025,.006),cap(P,(0,.17,.08),(.1,.35,.03),.025),cap(P,(.1,.35,.03),(.16,.3,.16),.022),k=.04),(-.2,-.3,-.02),(.25,.45,.5),.012,black,loc=(-.35,2.6,0),rot=(0,0,2.9))
frio((0,-3,6),700,(0,9,5),5); aim(light('AREA',(-8,-1,14),2600,'#8fc8f0',3),(0,9,6))
fog((-9,-3,0),(9,8.8,12),.006,'#cfe0e8',.4); fim((0,-3.2,1.9),(0,9,4.75),54)

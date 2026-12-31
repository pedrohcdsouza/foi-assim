from kit import *
world('#17405a',.1); par=mat('pa','#1a4654',.85,bump=.3,scale=6,var=.25); madeira(4,11); sala(4,11,5.6,par)
tela=mat('tl','#ffe0b4',1,emit=1.9); box(-2.35,2.35,10.7,10.8,1.6,4.5,tela,0)
box(-2.6,2.6,10.72,10.95,1.35,1.6,gold,.04); box(-2.6,2.6,10.72,10.95,4.5,4.75,gold,.04)
for s in(-1,1): curtain(s*2.85-.5,s*2.85+.5,10.5,.5,5.2,red,13,.1)
curtain(-3.4,3.4,10.45,4.7,5.5,red,13,.1); box(-3.6,3.6,10.0,11,0,.5,wood,.03)
# plateia correndo, silhuetas de costas e de lado
random.seed(9)
for i in range(13): x=random.uniform(-2.7,2.7); y=random.uniform(5.2,9.3); fig(x,y,random.choice([dark,navy,black,teal,red]),random.uniform(.95,1.07),random.choice(['up','up','down','clap']),random.choice([1.3,-1.3,1.6,-1.6,2.6]),random.choice([black,pew]),random.random()<.3)
# poltronas
def polt(x,y): box(x-.27,x+.27,y,y+.12,.42,1.0,red,.06); box(x-.27,x+.27,y+.12,y+.5,.38,.5,red,.05); box(x-.31,x-.26,y,y+.5,.1,.66,wood,.015); box(x+.26,x+.31,y,y+.5,.1,.66,wood,.015)
for r_ in range(5):
    for c in range(-5,6):
        if c!=0: polt(c*.6,1.7+r_*1.1)
for i in range(60): sdf(lambda P:np.minimum(ell(P,(0,0,0),(.017,.015,.013)),ell(P,(.015,.01,.005),(.013,.013,.012))),(-.03,-.03,-.03),(.04,.04,.03),.006,ivory,loc=(random.gauss(.0,.3),random.uniform(.6,2.4),.012)) if i<34 else None
o=lathe([(0,0),(.085,0),(.125,.24),(.118,.24),(.08,.012),(0,.012)],red,40,loc=(.12,1.15,.115),rot=(1.5,0,.7))
for k in range(8): a=k*.785; 
fig(-.15,3.0,black,1.06,'up',0,None,False,dark)
for s in(-1,1):
    for y in(3,6,9): lathe([(0,0),(.09,.03),(.14,.25),(.12,.25),(.07,.05)],gold,24,loc=(s*3.85,y,2.4)); quente((s*3.7,y,2.8),16,'#ff9a5c')
light('AREA',(0,10.4,3),420,'#ffd0a0',4.2,rot=(-math.pi/2,0,0),sy=2.6); frio((0,-2.2,4.6),260,(0,3,1)); lados(170,3,4,5.2); nevoa(4,11,5.6,.0055); fim((0,-1.9,2.0),(0,5,1.85),54)

from kit import *
world('#17505e',.12); par=mat('pa','#1f5560',.85,bump=.3,scale=6,var=.25); pr=mat('pr','#e8d2b4',.2,var=.15,scale=5); pt=mat('pt','#15424c',.2,var=.2,scale=5)
azulejo(3.4,8,pr,pt,.55); sala(3.4,8,4.6,par,(-.85,.85,0,3.1)); box(-5,5,12,12.1,-1,7,sunm,0).visible_shadow=False
for s in(-1,1):
    curtain(s*1.45-.5,s*1.45+.5,7.75,.05,3.6,red,14,.07)
    for y in(1.6,4.6): 
        box(min(s*3.4,s*3.25),max(s*3.4,s*3.25),y-.5,y+.5,1.5,2.9,gold,.03); box(min(s*3.24,s*3.2),max(s*3.24,s*3.2),y-.43,y+.43,1.57,2.83,teal,.01)
        lathe([(.0,0),(.07,.02),(.09,.2),(.06,.22)],warmm,20,loc=(s*3.15,y+.8,2.3)); quente((s*2.95,y+.8,2.4),14)
box(-2.0,2.0,7.7,7.95,3.55,3.75,gold,.03)
def mesa(x,y,r=.62,cheia=True):
    lathe([(r,.0+.02),(r*1.02,.3),(r*1.0,.7),(r*.99,.755),(0,.76)],white,90,lambda a,z:.045*math.sin(12*a)*max(0,1-z/.72),loc=(x,y,0))
    if cheia:
        candle(x,y+.05,.76,.2,.02,L=3); 
        for q in(-1,1): goblet(x+q*.2,y-.12,.76,1.15); lathe([(0,.004),(.12,.004),(.145,.018),(.14,.022),(0,.01)],ivory,40,loc=(x+q*.36,y,.76)); lathe([(0,.012),(.07,.03),(0,.06)],coral,20,loc=(x+q*.36,y,.765))
        lathe([(0,0),(.045,0),(.045,.2),(.018,.27),(.018,.36),(0,.36)],leaf,30,loc=(x+.05,y+.25,.76))
def cad(x,y,s): 
    box(x-.23,x+.23,y-.23,y+.23,.42,.5,red,.03); box(x+s*.22-.03,x+s*.22+.03,y-.22,y+.22,.5,1.2,wood,.03)
    for a in(-.2,.2):
        for b in(-.2,.2): tube([(x+a,y+b,0),(x+a,y+b,.45)],.02,wood)
mesa(0,2.5)
for s in(-1,1): person(s*.88,2.5,.55,dark if s<0 else grey,0,0,s*math.pi/2,.2,random.choice([black,pew])); cad(s*.93,2.5,s)
for x,y in((-2.2,5.2),(2.2,5.4),(-2.3,3.4)): mesa(x,y,.5); 
person(-2.2,5.85,.55,teal,0,0,math.pi); person(2.2,6.0,.55,red,0,0,math.pi)
# homem na porta
X,Y,Z=fig(0,7.6,black,1.06,'down',math.pi,None,False,black); casaco(0,7.6,black,1.06)
box(.3,.42,7.35,7.75,.62,.86,wood,.03)
# lustre
for r_,z in((.7,3.5),(.42,3.8)):
    tube([(r_*math.cos(a),4.4+r_*math.sin(a),z) for a in np.linspace(0,6.2,40)],.022,gold,close=True)
    for i in range(12 if r_>.5 else 7): a=6.283*i/(12 if r_>.5 else 7); candle(r_*math.cos(a),4.4+r_*math.sin(a),z+.02,.12,.014,L=.8 if i%4==0 else 0); tube([(r_*math.cos(a),4.4+r_*math.sin(a),z),(0,4.4,4.3)],.005,gold)
vaso(-1.05,.75,0,2.2,gold); vaso(1.05,.75,0,2.2,gold)
raio(13,-76,0); frio(e=150); lados(130,2.6,3,4.2); foco((0,1.2,4.3),(0,2.5,.9),240,'#ffd9b0',.55); nevoa(3.4,8,4.6,.014); fim((0,-1.75,1.95),(0,4.5,1.42),53)

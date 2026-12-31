from kit import *
world('#1c4a5e',.2); ceu((('0','#ffb070'),('.14','#f0705c'),('.36','#8a4a66'),('1','#0d3044')),70,30,.95,sol=(0,6.2,3.4)); morros(66,2.2,1.4,'#5b3a50',3)
pl=mat('pl','#8f9a94',.25,bump=.25,scale=7,var=.25); fer=mat('fe','#17303a',.4,bump=.1); br=mat('br','#3a3230',.95,bump=.9,scale=14,var=.5); dor=mat('do','#3c261e',.9,bump=.4)
for i in range(-1,14):
    for x0,x1 in((-4.6,-1.15),(1.15,4.6)): box(x0,x1,-3+i*1.5+.01,-1.52+i*1.5,-.1,.55,pl,.015)
for s in(-1,1): box(min(s*1.15,s*1.45),max(s*1.15,s*1.45),-3,19,.5,.565,gold,.01)
chao(br,30,-6,66,.03,-.12)
for i in range(46): box(-.95,.95,-3+i*.62,-2.76+i*.62,-.06,.05,dor,.02)
for s in(-1,1): box(s*.62-.035,s*.62+.035,-4,62,.05,.17,steel,.01)
# cobertura e colunas
for s in(-1,1):
    for y in(1.5,5.5,9.5,13.5):
        lathe([(.17,.55),(.17,.75),(.09,.85),(.075,3.2),(.12,3.3),(.16,3.45)],fer,24,loc=(s*2.5,y,0))
        for q in(-1,1): tube([(s*2.5,y,3.0),(s*2.5+q*.25,y,3.3),(s*2.5+q*.75,y,3.5)],.035,fer)
        lathe([(0,0),(.11,.03),(.13,.16),(0,.26)],warmm,20,loc=(s*2.5-s*.55,y,2.95)); tube([(s*2.5-s*.55,y,3.2),(s*2.5-s*.55,y,3.5)],.012,fer); quente((s*2.5-s*.55,y,2.9),45,'#ffb468')
    box(min(s*1.2,s*4.8),max(s*1.2,s*4.8),-1,16,3.5,3.62,teal,.02); 
    for k in range(34): x=s*1.2; box(x-.02,x+.02,-1+k*.5,-.78+k*.5,3.28,3.5,fer,.01)
# relogio suspenso no centro
CY=5.4; CZ=2.95
tube([(-1.3,CY,3.56),(1.3,CY,3.56)],.05,fer); tube([(-.25,CY,3.56),(-.25,CY,3.3)],.025,fer); tube([(.25,CY,3.56),(.25,CY,3.3)],.025,fer)
clock(0,CY-.02,CZ-.02,.5,6,5); lathe([(.5,0),(.56,.02),(.56,.1),(.5,.12)],gold,70,loc=(0,CY,CZ-.02),rot=(math.pi/2,0,0)); 
foco((0,1.6,2.0),(0,CY,CZ),130,'#ffe6c0',.35)
# homem na beira da plataforma, de costas, com marmita
for o in(1,): X,Y,Z=fig(-1.6,6.2,dark,1.04,'down',-.25,None,False,pew)
for ob in bpy.context.collection.objects:
    if (abs(ob.location.x+1.6)<.05 and abs(ob.location.y-6.2)<.05): ob.location.z+=.55
box(-1.42,-1.2,6.18,6.42,1.12,1.3,red,.03)
# bancos, malas, plantas
for y in(3.2,7.6): box(3.0,3.5,y-.7,y+.7,.95,1.02,wood,.02); box(3.45,3.52,y-.7,y+.7,1.0,1.55,wood,.02)
box(-3.5,-2.9,3.0,3.3,.55,1.0,red,.05); box(-3.3,-2.8,3.35,3.7,.55,.9,teal,.05); vaso(2.0,2.6,.55,1.8,gold); vaso(-2.1,2.2,.55,1.8,gold)
raio(10,-80,0,'#ff9a60'); frio((0,-3,5),380,(0,5,1.5),3); aim(light('AREA',(-4,2,6),260,'#3fb4c8',3),(0,6,1)); aim(light('AREA',(4,2,6),260,'#3fb4c8',3),(0,6,1))
fog((-7,-3,-.1),(7,45,9),.005,'#ffd4bc',.55); fim((0,-2.0,2.05),(0,6,1.95),53)

# pecas compartilhadas entre as cenas
from lib import *
_c=open('chapel.py').read(); _t=open('table.py').read()
def _g(s,a,b): i=s.index(a); return s[i:s.index(b,i)]
black=mat('bk','#120f18',.75); navy=mat('nv','#13283a',.7,bump=.1,scale=60); skin=mat('sk','#c98363',.5,sss=.2)
gold=mat('gd','#d99a55',.25,1); steel=mat('sl','#dfe8ea',.15,1); wax=mat('wx','#fbe8cf',.5,sss=.4); flame=mat('fl','#ff9a3c',1,emit=26)
ivory=mat('iv','#fff0dc',.6,sss=.3); coral=mat('co','#f0705a',.6,sss=.3); ox=mat('ox','#8e2333',.6,sss=.2); leaf=mat('lf','#1f5a4a',.5)
teal=mat('te','#1c6472',.8); wood=mat('wd','#5a1f1c',.25,bump=.08,scale=9,var=.4,coat=.6); pew=mat('pw','#4a2a1e',.45,bump=.2,scale=12,var=.4)
exec(_g(_c,"def tube(","for d,r in(")); exec(_g(_c,"def person(","hairs=[")); exec(_g(_c,"def rose(m)","for i in range(150)")); exec(_g(_c,"pet=[","for i in range(130)")); exec(_g(_c,"fp=[(0,0)","candelabra(-.86"))
def aim(o,at): o.rotation_euler=(Vector(at)-o.location).to_track_quat('-Z','Y').to_euler(); return o
def curtain(x0,x1,y,z0,z1,m,f=11,a=.13):
    V=[];F=[];n=int((x1-x0)*60)
    for i in range(n):
        x=x0+(x1-x0)*i/(n-1)
        for j in range(12): V.append((x,y+a*math.sin(x*f+.5*math.sin(x*3))+a*.4*math.sin(x*f*2.4+j*.1),z0+(z1-z0)*j/11))
    for i in range(n-1):
        for j in range(11): F.append((i*12+j,(i+1)*12+j,(i+1)*12+j+1,i*12+j+1))
    return obj('curt',V,F,m)

_p=open('party.py').read(); exec(_g(_p,"def body(","Y=4.1"))
red=mat('rd','#8e2333',.7); white=mat('whi','#efe6da',.8); dark=mat('dkk','#1b2630',.85); grey=mat('gry','#6f8086',.8)
glass=mat('gls','#ffffff',.03); glass.node_tree.nodes['Principled BSDF'].inputs['Transmission Weight'].default_value=1
sunm=mat('snm','#ff9560',1,emit=2.6); warmm=mat('wmm','#ffbf73',1,emit=5)
def clock(cx,cy,cz,r,h,m):
    q=r/.3
    lathe([(0,0),(.26*q,0),(.3*q,.02),(.3*q,.05),(.26*q,.07),(.25*q,.05),(0,.05)],gold,50,loc=(cx,cy,cz),rot=(math.pi/2,0,0)); lathe([(0,.055),(.25*q,.055)],ivory,50,loc=(cx,cy,cz),rot=(math.pi/2,0,0))
    for k in range(12): a=k*math.pi/6; tube([(cx+.2*q*math.sin(a),cy-.07,cz+.2*q*math.cos(a)),(cx+.23*q*math.sin(a),cy-.07,cz+.23*q*math.cos(a))],.006*q,black)
    a=math.radians(h*30+m/2);b=math.radians(m*6); tube([(cx,cy-.075,cz),(cx+.13*q*math.sin(a),cy-.075,cz+.13*q*math.cos(a))],.011*q,black); tube([(cx,cy-.08,cz),(cx+.2*q*math.sin(b),cy-.08,cz+.2*q*math.cos(b))],.007*q,black)
def planks(x0,x1,y0,y1,w=.24,L=1.4,m=None):
    m=m or [pew,wood]
    i=0;x=x0
    while x<x1:
        y=y0-(i%3)*.45
        while y<y1: box(x+.003,x+w-.003,y+.003,y+L-.003,-.05,0,m[(i*7+int(y*3))%len(m)],.004); y+=L
        x+=w;i+=1
def goblet(x,y,z,s=1,f=red):
    lathe([(0,0),(.035*s,.002),(.004*s,.012*s),(.004*s,.09*s),(.036*s,.125*s),(.042*s,.165*s),(.034*s,.21*s),(.033*s,.21*s),(.04*s,.165*s),(.034*s,.128*s),(0,.1*s)],glass,30,loc=(x,y,z)); lathe([(0,.105*s),(.032*s,.128*s),(.038*s,.155*s),(0,.155*s)],f,30,loc=(x,y,z))

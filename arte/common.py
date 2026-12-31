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

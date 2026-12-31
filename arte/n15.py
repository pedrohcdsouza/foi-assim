from kit import *
world('#a8707a',.2); ceu((('0','#ffb878'),('.18','#f0705c'),('.42','#8a4a66'),('1','#0f3548')),55,38,1.1,sol=(1.2,6.2,2.7)); morros(50,1.6,1.1,'#54364c',4)
gr=mat('gr','#2f6050',.95,bump=.6,scale=9,var=.35); chao(gr,40,-6,48,.03); cam=mat('ca','#8a7a72',.8,bump=.5,scale=8,var=.3); planks(-.8,.8,-3,15,.4,.7,[cam])
mur=mat('mu','#6f5a5a',.9,bump=.7,scale=9,var=.35)
for s in(-1,1):
    box(min(s*1.35,s*9),max(s*1.35,s*9),5.8,6.2,0,2.1,mur,.03); box(min(s*1.3,s*9),max(s*1.3,s*9),5.72,6.28,2.1,2.24,cam,.03)
    box(s*1.35-.35,s*1.35+.35,5.6,6.4,0,2.9,mur,.04); box(s*1.35-.43,s*1.35+.43,5.5,6.5,2.9,3.05,cam,.04); lathe([(0,3.05),(.2,3.06),(.1,3.16),(.24,3.4),(.17,3.62),(0,3.7)],warmm,30,loc=(s*1.35,6,0)); quente((s*1.35,5.5,3.4),60,'#ffb060')
# portao fechado
for i in range(13): x=-.96+i*.16; h=2.35+.5*math.cos(x*1.5); tube([(x,6,0.08),(x,6,h)],.018,black); lathe([(.035,0),(0,.13)],gold,10,loc=(x,6,h))
for z in(.2,1.1,2.1): tube([(-1,6,z),(1,6,z)],.022,black)
tube([(.2*math.cos(a),5.97,1.6+.2*math.sin(a)) for a in np.linspace(0,6.2,30)],.018,gold,close=True)
# casa ao fundo
cs=mat('cs','#3c3048',.9); box(-2.6,2.6,19,23,0,4.2,cs,.03); prism([(-3,4.2),(3,4.2),(0,6.6)],19,23,mat('te2','#2a2036',.9),.03,rot=(math.pi/2,0,0),loc=(0,42,0)); 
for x,z in((-1.6,1.3),(1.6,1.3),(-1.6,3.0),(1.6,3.0),(0,3.0)): box(x-.4,x+.4,18.9,19.02,z,z+.9,warmm if x<0 else black,0)
# quatro caes atras do portao
def cao(x,y,yaw,s=1,m=black):
    def f(P):
        b=smin(ell(P,(0,0,.62),(.17,.38,.2)),ell(P,(0,-.28,.66),(.17,.2,.24)),cap(P,(0,-.4,.78),(0,-.52,1.0),.12,.1),ell(P,(0,-.6,1.04),(.11,.14,.11)),cap(P,(0,-.68,1.0),(0,-.86,.97),.065,.045),k=.09)
        l=[cap(P,(q*.1,t,.55),(q*.11,t+(-.03 if t<0 else .06),.05),.07,.04) for q in(-1,1) for t in(-.3,.3)]
        e=[cap(P,(q*.07,-.55,1.12),(q*.09,-.53,1.27),.035,.008) for q in(-1,1)]
        return smin(b,*l,*e,cap(P,(0,.36,.7),(0,.58,.88),.035,.015),k=.05)
    sdf(f,(-.35,-1.0,-.02),(.35,.7,1.35),.022,m,loc=(x,y,0),rot=(0,0,yaw),scale=(s,s,s))
    for q in(-1,1): c_,s_=math.cos(yaw),math.sin(yaw); X,Y=q*.045,-.72; lathe([(0,0),(.013,0),(0,.004)],warmm,8,loc=(x+s*(X*c_-Y*s_),y+s*(X*s_+Y*c_)-.005,1.075*s),rot=(math.pi/2,0,0))
cao(-.55,6.9,.12,1.05); cao(.5,6.8,-.1,1.12); cao(-.05,8.3,.05,1.0,mat('ct','#2c1a18',.8)); cao(1.0,8.6,-.3,1.0)
# tigela vazia e corrente; jornal acumulado
lathe([(0,0),(.17,0),(.22,.11),(.2,.11),(.15,.02),(0,.02)],steel,40,loc=(-.45,2.4,.0)); 
for i in range(6): lathe([(0,-.17),(.045,-.17),(.045,.17),(0,.17)],ivory,20,loc=(random.uniform(-.2,.75),random.uniform(1.9,3.6),.05),rot=(0,math.pi/2,random.uniform(-.7,.7)))
for s in(-1,1):
    for k in range(9): x=s*random.uniform(1.1,3.2); y=random.uniform(2.2,5.4); sdf(lambda P:smin(*[ell(P,(random.Random(k*9+q).uniform(-.2,.2),random.Random(k*3+q).uniform(-.2,.2),.2+random.Random(k+q).uniform(0,.2)),(.28,.28,.26)) for q in range(4)],k=.12),(-.6,-.6,-.1),(.6,.6,.8),.05,leaf,loc=(x,y,0)); inst(random.choice(R),(x,y-.35,.45),(1.2,0,0),1.4)
raio(9,-78,-2); frio((0,-3,5),480,(0,4,1),3); aim(light('AREA',(-4,2,5),300,'#3fb4c8',3),(0,6,1)); aim(light('AREA',(4,2,5),240,'#ff9a78',3),(0,6,1)); foco((0,2.5,4.5),(0,7,.8),420,'#8fd8e8',.6)
fog((-9,-3,0),(9,30,7),.012,'#ffd0b8',.5); fim((0,-2.3,1.7),(0,6,1.95),53)

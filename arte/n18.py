from kit import *
world('#17505e',.13); par=mat('pa','#1c5361',.85,bump=.3,scale=6,var=.3); madeira(2.8,5.4); sala(2.8,5.4,4,par,(-1.05,1.05,.0,2.9)); box(-5,5,9,9.1,-1,6,sunm,0).visible_shadow=False; morros(8.8,.55,.22,'#a0584e',2)
for x in(-1.05,-.02,1.0): box(x,x+.05,5.4,5.46,0,2.9,wood,.008)
for z in(.9,1.9): box(-1.05,1.05,5.4,5.46,z,z+.05,wood,.008)
for s in(-1,1): curtain(s*1.35-.42,s*1.35+.42,5.15,.03,3.3,red,14,.07)
tube([(-2,5.15,3.33),(2,5.15,3.33)],.03,gold)
# casal dancando abracado, silhueta
def par_(P):
    h=smin(ell(P,(-.2,0,1.2),(.2,.13,.27)),ell(P,(-.18,0,.93),(.17,.13,.15)),cap(P,(-.2,-.17,1.4),(-.2,.17,1.4),.07),cap(P,(-.2,0,1.42),(-.18,0,1.56),.05),cap(P,(-.2,-.08,.9),(-.24,-.1,.05),.09,.055),cap(P,(-.2,.08,.9),(-.18,.12,.05),.09,.055),cap(P,(-.18,-.2,1.36),(.02,-.26,1.16),.055,.045),cap(P,(.02,-.26,1.16),(.24,-.16,1.12),.045,.035),k=.06)
    m=smin(ell(P,(.16,0,1.15),(.14,.12,.24)),cap(P,(.16,-.13,1.32),(.16,.13,1.32),.055),cap(P,(.16,0,1.34),(.12,0,1.48),.04),cap(P,(.16,-.15,1.3),(-.04,-.19,1.42),.045,.038),cap(P,(-.04,-.19,1.42),(-.2,-.08,1.47),.038,.03),k=.05); return np.minimum(h,m)
sdf(par_,(-.5,-.42,-.02),(.45,.32,1.75),.015,dark,loc=(0,3.95,0)); lathe([(.4,.05),(.33,.4),(.24,.75),(.13,1.05)],red,80,lambda a,z:.09*math.sin(11*a)*(1-z),loc=(.17,3.95,0))
sdf(lambda P:smin(ell(P,(0,0,0),(.105,.095,.125)),k=.02),(-.16,-.16,-.17),(.16,.16,.17),.012,skin,loc=(-.17,3.95,1.68),rot=(0,.15,0)); sdf(lambda P:ell(P,(-.03,0,.03),(.11,.108,.112)),(-.18,-.16,-.12),(.13,.16,.18),.012,black,loc=(-.17,3.95,1.69),rot=(0,.15,0))
sdf(lambda P:ell(P,(0,0,0),(.095,.088,.115)),(-.15,-.15,-.16),(.15,.15,.16),.012,skin,loc=(.1,3.95,1.58),rot=(0,-.2,0)); sdf(lambda P:smin(ell(P,(.03,0,.025),(.102,.1,.108)),ell(P,(.11,0,-.12),(.06,.08,.14)),k=.04),(-.14,-.16,-.32),(.22,.16,.18),.012,pew,loc=(.1,3.95,1.6))
# mesinha com caixa de joia aberta e anel enorme em primeiro plano
lathe([(0,.0),(.3,0),(.28,.04),(.06,.1),(.05,.62),(.1,.7),(.62,.74),(.64,.78),(0,.78)],wood,70,loc=(0,1.5,0)); lathe([(.64,.782),(.72,.70),(.74,.52),(.73,.52),(.7,.68),(.0,.785)],ivory,120,lambda a,z:.04*math.sin(16*a) if z<.75 else 0,loc=(0,1.5,.0))
BZ=.79; vl=mat('vl','#1d2f3c',.9); ve=mat('vv','#7a1f30',.95,bump=.2,scale=60)
box(-.19,.19,1.32,1.62,BZ,BZ+.13,vl,.02); box(-.165,.165,1.345,1.595,BZ+.125,BZ+.145,ve,.02); box(-.19,.19,-.02,.02,0,.3,vl,.02,loc=(0,1.63,BZ+.12),rot=(-.25,0,0)); box(-.16,.16,-.03,-.015,.03,.27,ve,.01,loc=(0,1.63,BZ+.12),rot=(-.25,0,0))
AZ=BZ+.245; og=mat('og','#c8924c',.3,1,bump=.35,scale=70,var=.35)
tube([(.092*math.cos(a),1.47,AZ+.092*math.sin(a)) for a in np.linspace(0,6.2,60)],.0135,og,14,True); tube([(.092*math.cos(a),1.458,AZ+.092*math.sin(a)) for a in np.linspace(0,6.2,60)],.005,og,8,True)
gem=mat('gm','#c01832',.02); gem.node_tree.nodes['Principled BSDF'].inputs['Transmission Weight'].default_value=.55; gem.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=hexc('#ff2440'); gem.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.6
o=lathe([(0,-.045),(.052,.0),(.05,.018),(.03,.036),(0,.036)],gem,8,loc=(0,1.47,AZ+.128)); o.data.polygons.foreach_set('use_smooth',[False]*len(o.data.polygons))
lathe([(.02,-.04),(.056,-.006),(.058,.006),(.05,.004)],og,30,loc=(0,1.47,AZ+.128))
for k in range(8): a=k*math.pi/4; tube([(.05*math.cos(a),1.47+.05*math.sin(a),AZ+.12),(.044*math.cos(a),1.47+.044*math.sin(a),AZ+.152)],.006,og)
for x,y,h in((-.42,1.55,.3),(.44,1.62,.24),(.36,1.3,.14)): candle(x,y,BZ-.005,h,.026,L=2.2); lathe([(.06,0),(.05,.02),(.028,.03)],gold,24,loc=(x,y,BZ-.005))
goblet(-.3,1.28,BZ,1.1); goblet(-.42,1.2,BZ,1.1); tube([(-.55+.0*i,1.7,BZ) for i in range(2)],.001,red)
for i in range(26): r_=random.uniform(.2,.58);a=random.uniform(0,6.28); inst(random.choice(pet),(r_*math.cos(a),1.5+r_*math.sin(a),BZ+.004),(0,0,random.uniform(0,6)),.9)
for i in range(60): inst(random.choice(pet),(random.uniform(-1.6,1.6),random.uniform(2.3,5),.008),(0,0,random.uniform(0,6)),1.2)
# gramofone e quadros
box(1.65,2.35,4.4,5.0,0,.8,wood,.02); box(1.75,2.25,4.45,4.95,.8,1.0,wood,.03); lathe([(0,1.0),(.2,1.0),(.2,1.02),(0,1.02)],black,40,loc=(2.0,4.7,0)); lathe([(.03,0),(.05,.2),(.12,.42),(.3,.6),(.29,.6),(.1,.42)],gold,50,lambda a,z:.05*math.cos(9*a) if z>.4 else 0,loc=(2.0,4.75,1.2),rot=(.75,-.45,0)); tube([(2.0,4.9,1.0),(2.0,4.95,1.25),(2.0,4.78,1.22)],.03,gold)
vaso(-2.05,4.6,0,2.6,teal)
raio(12,-75,3); frio(e=200); lados(150,2.2,2.3,3.7); foco((.5,.1,3.2),(0,1.47,1.0),70,'#fff0dc',.3); nevoa(2.8,5.4,4,.013); fim((0,-.55,1.75),(0,3.6,1.28),54)

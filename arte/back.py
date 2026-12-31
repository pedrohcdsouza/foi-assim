import math
W,H=600,900; g='#e9b071'; o=[]
def p(d,w=3,f='none',s=g,x=''): o.append(f'<path d="{d}" fill="{f}" stroke="{s}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {x}/>')
def c(x,y,r,f='none',w=3,s=g): o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{s}" stroke-width="{w}"/>')
for i,(m,w) in enumerate(((22,7),(36,2.5),(58,2.5))): o.append(f'<rect x="{m}" y="{m}" width="{W-2*m}" height="{H-2*m}" rx="{26-i*6}" fill="none" stroke="{g}" stroke-width="{w}"/>')
for x in range(76,W-60,28): 
    for y in(47,H-47): c(x,y,4,g,0)
for y in range(76,H-60,28):
    for x in(47,W-47): c(x,y,4,g,0)
half=[]
o_save=o; o=half
# corner scrolls
for fx in(1,-1):
    o.append(f'<g transform="translate({0 if fx==1 else W} 0) scale({fx} 1)">')
    p('M72 210 C72 130 130 72 210 72',4); p('M72 170 C96 168 112 150 108 130 C104 114 84 116 86 132 C88 142 98 140 98 134',3); p('M170 72 C168 96 150 112 130 108 C114 104 116 84 132 86 C142 88 140 98 134 98',3)
    p('M92 92 C120 100 150 130 158 158 C130 150 100 120 92 92 Z',2,g); 
    for k in range(5): a=.25+k*.27; p(f'M{150+0*k} 150 L{150+math.cos(a)*(70+8*(k%2))} {150+math.sin(a)*(70+8*(k%2))}',2.5); c(150+math.cos(a)*(80+8*(k%2)),150+math.sin(a)*(80+8*(k%2)),4,g,0)
    # lilies side
    p('M96 430 C120 380 110 320 84 270',3); p('M100 380 C130 372 150 350 152 322 C126 326 106 346 100 380 Z',2,g); p('M106 340 C92 322 88 300 94 282',2.5); p('M98 410 C82 392 76 372 78 350',2.5)
    o.append('</g>')
# candle
p('M282 330 L282 190 C290 182 310 182 318 190 L318 330',4); p('M282 215 C276 240 288 246 284 262 M318 205 C326 236 314 244 317 268',3)
p('M300 176 C276 150 290 128 300 98 C310 128 324 150 300 176 Z',3,g); p('M300 168 C292 156 296 146 300 136 C304 146 308 156 300 168 Z',0,'#0c2a35','none')
for k in range(13):
    a=math.pi+math.pi*k/12; r1,r2=62,(92 if k%2 else 80); p(f'M{300+r1*math.cos(a)} {150+r1*math.sin(a)} L{300+r2*math.cos(a)} {150+r2*math.sin(a)}',3)
p('M262 330 H338 M250 342 H350',5)
o=o_save; H2=''.join(half); o.append(H2+f'<g transform="rotate(180 {W/2} {H/2})">{H2}</g>')
# centre eye with question-tear
for k in range(48):
    a=2*math.pi*k/48; r1,r2=104,(132 if k%4==0 else 120 if k%2==0 else 113); p(f'M{300+r1*math.cos(a)} {450+r1*math.sin(a)} L{300+r2*math.cos(a)} {450+r2*math.sin(a)}',2.5)
c(300,450,98,'#0c2a35',5); c(300,450,88,'none',2)
p('M222 450 C250 404 350 404 378 450 C350 496 250 496 222 450 Z',5); c(300,450,27,g,0); c(300,450,12,'#0c2a35',0); c(309,441,5,g,0)
for a,b in((-60,-28),(-35,-40),(0,-45),(35,-40),(60,-28)): p(f'M{300+a} {450+b*.93} L{300+a*1.2} {450+b*1.32}',4)
svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}"><rect width="{W}" height="{H}" rx="34" fill="BG"/>'+''.join(o)+'</svg>'
open('back.svg','w').write(svg.replace('BG','#0c2a35'))

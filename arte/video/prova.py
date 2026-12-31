import sys
from playwright.sync_api import sync_playwright
from PIL import Image
ts=list(map(float,sys.argv[1:]))
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':540,'height':960},device_scale_factor=2); er=[]; g.on('pageerror',lambda e:er.append(str(e))); g.goto('file://'+__import__("os").path.abspath("v.html")+''); print(g.evaluate('pronto'),er); im=[]
    for t in ts: g.evaluate('t=>quadro(t)',t); g.screenshot(path='/tmp/q.jpg',type='jpeg',quality=92); im.append(Image.open('/tmp/q.jpg').convert('RGB').resize((405,720)))
    b.close()
c=6; r=(len(im)+c-1)//c; o=Image.new('RGB',(c*410,r*725),'white')
for i,x in enumerate(im): o.paste(x,((i%c)*410,(i//c)*725))
o.save('/tmp/prova.png')

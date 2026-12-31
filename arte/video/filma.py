import sys,subprocess,os
from playwright.sync_api import sync_playwright
F=30
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':540,'height':960},device_scale_factor=2); g.goto('file://'+__import__("os").path.abspath("v.html")+''); g.evaluate('pronto')
    for c in sys.argv[1:]:
        n,a,z=c.split(':'); a,z=int(a),int(z); tmp=f'tmp_{n}.mp4'
        f=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate',str(F),'-c:v','mjpeg','-i','-','-vf','scale=in_range=full:out_range=tv,format=yuv420p','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','-color_range','tv',tmp],stdin=subprocess.PIPE)
        for k in range(a,z): g.evaluate('t=>quadro(t)',k/F); f.stdin.write(g.screenshot(type='jpeg',quality=92))
        f.stdin.close(); assert f.wait()==0; os.rename(tmp,f'c_{n}.mp4'); print(n,'ok',flush=True)
    b.close()

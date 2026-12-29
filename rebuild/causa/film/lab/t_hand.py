# hands: rings on the water, a line in the sand, drops on the glass
import sys,http.server,threading,os,math
from playwright.sync_api import sync_playwright
os.chdir('/home/claude/f/site')
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),Q); threading.Thread(target=srv.serve_forever,daemon=True).start(); port=srv.server_address[1]; R='/home/claude/f/r/'
W,H=1512,827
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); g=b.new_page(viewport={'width':W,'height':H},device_scale_factor=1); g.on('console',lambda m:print('·',m.text[:600]) if 'Driver Message' not in m.text and 'favicon' not in m.text else None); g.on('pageerror',lambda e:print('!',e)); g.goto(f'http://127.0.0.1:{port}/dev.html'); g.wait_for_function('document.documentElement.dataset.ready',timeout=60000); g.wait_for_function('document.documentElement.classList.contains("on")',timeout=60000); g.wait_for_timeout(2500)
    what=sys.argv[1] if len(sys.argv)>1 else 'hero'
    def path(pts,down=False):
        g.mouse.move(*pts[0]); 
        if down: g.mouse.down()
        for a in pts[1:]: g.mouse.move(*a); g.wait_for_timeout(30)
        if down: g.mouse.up()
    if what=='hero':
        path([(1000+i*24,665+10*math.sin(i*.6)) for i in range(16)]); print(g.evaluate('({rp:L.hand.rp,last:L.hand.last})')); g.wait_for_timeout(250); g.screenshot(path=R+'h0.jpg',type='jpeg',quality=92)
        path([(500+i*13,770-28*math.sin(i*.38)) for i in range(58)],True); print(g.evaluate('''(()=>{const gl=L.gl,h=L.hand;gl.bindFramebuffer(gl.FRAMEBUFFER,h.fb);const a=new Float32Array(1280*1280*4);gl.readPixels(0,0,1280,1280,gl.RGBA,gl.FLOAT,a);let m=[0,0,0,0],n=0;for(let i=0;i<a.length;i++){if(a[i]>m[i%4])m[i%4]=a[i];if(a[i]>.001)n++}return {m,n,tro:h.tro,on:h.on,last:h.last}})()''')); g.screenshot(path=R+'h1.jpg',type='jpeg',quality=92)
        path([(560+i*20,735+4*math.sin(i*.6)) for i in range(26)]); g.screenshot(path=R+'h2.jpg',type='jpeg',quality=92)
        print(g.evaluate('({on:L.hand.on,rp:L.hand.rp.length,live:L.hand.live,tro:L.hand.tro})'))
    else:
        v=float(what); g.evaluate('v=>go(v,900)',v); g.wait_for_timeout(2500); g.screenshot(path=R+'d0.jpg',type='jpeg',quality=92); print(g.evaluate('({d:L.hand.drops.length,w:L.hand.wet,p:F.where(S.y/(innerHeight/100))-F.place("fall",0)})')); g.wait_for_timeout(2500); g.screenshot(path=R+'d1.jpg',type='jpeg',quality=92)
    b.close()

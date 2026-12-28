# the page itself: t_site.py out "v1,v2,.." [w h d] [file]
import sys,http.server,threading,os
from playwright.sync_api import sync_playwright
os.chdir('/home/claude/f/site')
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),Q); threading.Thread(target=srv.serve_forever,daemon=True).start(); port=srv.server_address[1]
out,vs=os.path.join('/home/claude/f',sys.argv[1]),sys.argv[2].split(','); w,h,d=(int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5])) if len(sys.argv)>5 else (1512,827,1); f=sys.argv[6] if len(sys.argv)>6 else 'dev.html'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); g=b.new_page(viewport={'width':w,'height':h},device_scale_factor=d); g.on('console',lambda m:print('·',m.text[:300]) if 'Driver Message' not in m.text and 'favicon' not in m.text else None); g.on('pageerror',lambda e:print('!',e)); g.goto(f'http://127.0.0.1:{port}/{f}'); g.wait_for_function('document.documentElement.dataset.ready',timeout=60000)
    for i,v in enumerate(vs):
        v=g.evaluate('([n,i])=>F.vhOf(n,i)',[v.split(':')[0],float(v.split(':')[1])]) if ':' in v else float(v)
        g.evaluate('v=>go(v,900)',v)
        for _ in range(40):
            k=g.evaluate('(()=>{const p=F.where(S.y/(innerHeight/100)),q=F.pair(p);return [p,R.has(q.i),R.has(q.j),R.tex.size]})()')
            if k[1] and k[2]: break
            g.wait_for_timeout(300)
        g.wait_for_timeout(1500); g.screenshot(path=out.replace('%','%02d'%i),type='jpeg',quality=90,timeout=180000); print(v,k)
    b.close()

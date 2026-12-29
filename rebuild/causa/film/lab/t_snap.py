# one picture right after something was done: t_snap.py v "js" out [dpr] [wait]
import sys,http.server,threading,os,base64
from playwright.sync_api import sync_playwright
os.chdir('/home/claude/f/site')
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),Q); threading.Thread(target=srv.serve_forever,daemon=True).start(); port=srv.server_address[1]
v,js,out=float(sys.argv[1]),sys.argv[2],sys.argv[3]; d=float(sys.argv[4]) if len(sys.argv)>4 else 1
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); g=b.new_page(viewport={'width':1512,'height':827},device_scale_factor=d); g.on('console',lambda m:print('·',m.text[:600]) if 'Driver Message' not in m.text and 'favicon' not in m.text else None); g.on('pageerror',lambda e:print('!',e)); g.goto(f'http://127.0.0.1:{port}/dev.html'); g.wait_for_function('document.documentElement.dataset.ready',timeout=60000); g.wait_for_function('document.documentElement.classList.contains("on")',timeout=60000)
    g.evaluate('v=>go(v,900)',v)
    for _ in range(80):
        k=g.evaluate('(()=>{const p=F.where(S.y/(innerHeight/100)),q=F.pair(p);return [p,R.has(q.i),R.has(q.j),R.tex.size]})()')
        if k[1] and k[2]: break
        g.wait_for_timeout(300)
    g.wait_for_timeout(1200)
    for i,j in enumerate(js.split('@@')): r=g.evaluate('j=>snap(()=>eval(j))',j); open(out.replace('%',str(i)),'wb').write(base64.b64decode(r.split(',')[1]))
    b.close()

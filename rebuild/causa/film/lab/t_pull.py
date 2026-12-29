# what is seen while the film finishes its move by itself: t_pull.py "v,…" n
import sys,http.server,threading,os
from playwright.sync_api import sync_playwright
os.chdir('/home/claude/f/site')
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),Q); threading.Thread(target=srv.serve_forever,daemon=True).start(); port=srv.server_address[1]
vs=[float(x) for x in sys.argv[1].split(',')]; n=int(sys.argv[2]); tag=sys.argv[3]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); g=b.new_page(viewport={'width':390,'height':844},device_scale_factor=.7); g.on('pageerror',lambda e:print('!',e)); g.goto(f'http://127.0.0.1:{port}/dev_pt.html'); g.wait_for_function('document.documentElement.dataset.ready',timeout=60000); g.wait_for_timeout(2500)
    for i,v in enumerate(vs):
        g.evaluate('v=>{info.free=1;go(v-6,900)}',v); g.wait_for_timeout(1600); g.evaluate('v=>{go(v,900)}',v)
        for _ in range(30):
            k=g.evaluate('(()=>{const q=F.pair(info.at||0);return R.has(q.i)&&R.has(q.j)})()')
            if k: break
            g.wait_for_timeout(200)
        g.wait_for_timeout(500); g.evaluate('info.free=0'); a=[]
        for k in range(n):
            g.screenshot(path='/home/claude/f/r/u_%s_%02d_%02d.jpg'%(tag,i,k),type='jpeg',quality=85); a.append(round(g.evaluate('info.at'),1)); g.wait_for_timeout(260)
        print(v,a,flush=True)
    b.close()

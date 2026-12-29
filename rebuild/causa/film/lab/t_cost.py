# how heavy every place of the film is for the renderer: t_cost.py [dev_pt.html] [w h] ; prints the slowest
import http.server,threading,os,sys
from playwright.sync_api import sync_playwright
os.chdir('/home/claude/f/site')
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),Q); threading.Thread(target=srv.serve_forever,daemon=True).start(); port=srv.server_address[1]
f=sys.argv[1] if len(sys.argv)>1 else 'dev_pt.html'; w,h=(int(sys.argv[2]),int(sys.argv[3])) if len(sys.argv)>3 else (390,844); L=sys.argv[4].split(',') if len(sys.argv)>4 else ['fall:%g'%(k+.5) for k in range(0,47,4)]+['avenue:%g'%(k+.5) for k in range(0,37,4)]+['domino:%g'%(k+.5) for k in range(1,54,3)]+['bowl:%g'%(k+.5) for k in range(0,8,2)]+['sun:%g'%(k+.5) for k in range(0,59,5)]+['gates:%g'%(k+.5) for k in range(0,44,3)]+['sand:%g'%(k+.5) for k in range(0,48,5)]+['dusk:%g'%(k+.5) for k in range(0,106,9)]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); g=b.new_page(viewport={'width':w,'height':h},device_scale_factor=1); g.goto(f'http://127.0.0.1:{port}/{f}'); g.wait_for_function('document.documentElement.classList.contains("on")',timeout=60000); g.evaluate('info.free=1'); R=[]
    for x in L:
        v=g.evaluate('([s,k])=>F.vhOf(s,k)',[x.split(':')[0],float(x.split(':')[1])]); g.evaluate('v=>go(v,300)',v)
        for _ in range(60):
            k=g.evaluate('(()=>{const p=F.where(S.y/(innerHeight/100)),q=F.pair(p);return R.has(q.i)&&R.has(q.j)&&R.tex.size>3})()')
            if k: break
            g.wait_for_timeout(200)
        R.append((g.evaluate('()=>{const t=performance.now();snap(()=>{info.f=.01});snap(()=>{info.f=.01});return (performance.now()-t)/2}'),x))
    print('median %.0f ms'%sorted(R)[len(R)//2][0]); print([(x,round(t)) for t,x in sorted(R,reverse=True)[:14]]); b.close()

# plays with the page and keeps frames: act.py script.js names...
import sys,time
from playwright.sync_api import sync_playwright
code=open(sys.argv[1]).read(); W,H,D=1512,827,1
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--test-type'])
    g=b.new_page(viewport={'width':W,'height':H},device_scale_factor=D); log=[]
    g.on('console',lambda m:log.append(m.type+': '+m.text[:900])); g.on('pageerror',lambda e:log.append('PAGEERROR '+str(e)[:900]))
    g.goto('http://localhost:8123/'+(sys.argv[2] if len(sys.argv)>2 else 'index.dev.html')); g.wait_for_function('document.documentElement.classList.contains("live")',timeout=120000)
    n=[0]
    def shot(name=None): f='/tmp/pv/a_%s.png'%(name or n[0]); g.screenshot(path=f,timeout=120000); n[0]+=1; print('shot',f)
    def to(s,wait=900): g.evaluate('s=>{window.__s=s; __ll.st.s=s; __ll.dirty()}',s); g.wait_for_timeout(wait)
    exec(code)
    for l in log[:20]:
        if 'GL_CLOSE' not in l: print(l)
    b.close()

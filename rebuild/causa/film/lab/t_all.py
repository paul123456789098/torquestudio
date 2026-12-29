# everything a visitor can do in the finished file: t_all.py file [w h]
import sys,time,os
from playwright.sync_api import sync_playwright
f=os.path.abspath(sys.argv[1]); w,h=(int(sys.argv[2]),int(sys.argv[3])) if len(sys.argv)>3 else (1512,827); bad=[]; out=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); g=b.new_page(viewport={'width':w,'height':h},device_scale_factor=float(os.environ.get('DSF','1')))
    g.on('console',lambda m:bad.append(('console',m.type,m.text[:200])) if m.type in('error','warning') and 'Driver Message' not in m.text and 'GPU stall' not in m.text else None); g.on('pageerror',lambda e:bad.append(('error',str(e)[:300]))); g.on('request',lambda r:out.append(r.url[:120]) if not r.url.startswith(('file:','data:','blob:')) else None)
    t=time.time(); g.goto('file://'+f); g.wait_for_function('document.documentElement.classList.contains("on")',timeout=120000); print('first picture %.1f s'%(time.time()-t)); vh=h/100
    H=g.evaluate('document.documentElement.scrollHeight'); print('height',H,'overflow x',g.evaluate('document.documentElement.scrollWidth-innerWidth'))
    def go(v,ms=2500): g.evaluate('y=>scrollTo({top:y,behavior:"instant"})',v*vh); g.wait_for_timeout(ms)
    def vis(s): return g.evaluate('s=>{const e=document.querySelector(s);if(!e)return null;const r=e.getBoundingClientRect();return [getComputedStyle(e).visibility,Math.round(r.left),Math.round(r.top),Math.round(r.right),Math.round(r.bottom)]}',s)
    # wheel: one click moves the page
    g.mouse.move(w/2,h*.8); g.mouse.wheel(0,120); g.wait_for_timeout(1500); print('one wheel click ->',g.evaluate('Math.round(scrollY)'))
    A=eval(open('/home/claude/f/marks.txt').read()) if os.path.exists('/home/claude/f/marks.txt') else {}
    only=os.environ.get('STEPS')
    for name,v,js in A.get('steps',[]):
        if only and name not in only.split(','): continue
        t0=time.time()
        go(v,3500); r=g.evaluate(js); print(name,r,'%.0f s'%(time.time()-t0),flush=True)
    if only: b.close(); print('bad',bad[:10],len(bad)); print('outside',sorted(set(out))[:10]); sys.exit()
    # fast down, fast back
    for d in (1,-1):
        for i in range(24): g.mouse.wheel(0,d*h*1.6); g.wait_for_timeout(60)
        g.wait_for_timeout(1500)
    g.set_viewport_size({'width':1280,'height':680}); g.wait_for_timeout(1200); g.set_viewport_size({'width':w,'height':h}); g.wait_for_timeout(800); print('after resize',g.evaluate('[scrollY,document.documentElement.scrollHeight]'))
    b.close()
print('bad',bad[:10],len(bad)); print('outside',sorted(set(out))[:10])

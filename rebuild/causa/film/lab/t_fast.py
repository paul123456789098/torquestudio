# a hurried visitor: flings the page down and up, resizes the window, drags the disc and the sun; nothing may break. t_fast.py file
import sys,time,os
from playwright.sync_api import sync_playwright
f=os.path.abspath(sys.argv[1]); w,h=1512,827; bad=[]; out=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); g=b.new_page(viewport={'width':w,'height':h},device_scale_factor=float(os.environ.get('DSF','1')))
    g.on('console',lambda m:bad.append((m.type,m.text[:200])) if m.type in('error','warning') and 'Driver Message' not in m.text and 'GPU stall' not in m.text else None); g.on('pageerror',lambda e:bad.append(('error',str(e)[:300]))); g.on('request',lambda r:out.append(r.url[:120]) if not r.url.startswith(('file:','data:','blob:')) else None)
    g.goto('file://'+f); g.wait_for_function('document.documentElement.classList.contains("on")',timeout=120000); g.wait_for_timeout(1500)
    g.mouse.move(700,180); g.mouse.down(); g.mouse.move(860,190,steps=5); g.wait_for_timeout(700); g.mouse.up(); g.wait_for_timeout(400); print('after the disc',g.evaluate('[scrollY,document.documentElement.className]'),flush=True)
    for d in (1,-1):
        t=time.time()
        for i in range(30): g.mouse.wheel(0,d*h*1.3); g.wait_for_timeout(40)
        g.wait_for_timeout(2500); print('fling',d,g.evaluate('scrollY'),'%.1f s'%(time.time()-t),flush=True)
    for s in ((1280,680),(1100,860),(2300,820),(1512,827)): g.set_viewport_size({'width':s[0],'height':s[1]}); g.wait_for_timeout(900); print(s,g.evaluate("(()=>{const r=document.getElementById('film').getBoundingClientRect();return [r.left,r.top,r.width,r.height,document.documentElement.className,document.documentElement.scrollWidth-innerWidth]})()"),flush=True)
    g.keyboard.press('End'); g.wait_for_timeout(2500); print('End',g.evaluate('[scrollY,document.documentElement.scrollHeight-innerHeight]')); g.keyboard.press('Home'); g.wait_for_timeout(2000); print('Home',g.evaluate('scrollY')); b.close()
print('bad',bad[:10],len(bad)); print('outside',sorted(set(out))[:10])

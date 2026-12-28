# frames of the page in a headless browser: shot.py "s1,s2,..." [w h dpr] [page] [js]
import sys,time,asyncio
from playwright.sync_api import sync_playwright
S=[float(x) for x in sys.argv[1].split(',')]; W=int(sys.argv[2]) if len(sys.argv)>2 else 1512; H=int(sys.argv[3]) if len(sys.argv)>3 else 827; D=float(sys.argv[4]) if len(sys.argv)>4 else 1; PG=sys.argv[5] if len(sys.argv)>5 else 'index.dev.html'; JS=sys.argv[6] if len(sys.argv)>6 else ''
with sync_playwright() as p:
    b=p.chromium.launch(channel=None,args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--test-type'])
    b.new_page().goto('about:blank'); g=b.new_page(viewport={'width':W,'height':H},device_scale_factor=D); log=[]
    g.on('console',lambda m:log.append(m.type+': '+m.text[:1500])); g.on('pageerror',lambda e:log.append('PAGEERROR '+str(e)[:1500]))
    t=time.time(); g.goto('http://localhost:8123/'+PG); 
    try: g.wait_for_function('document.documentElement.classList.contains("live")',timeout=120000); print('live %.1fs'%(time.time()-t))
    except Exception as e: print('not live',str(e)[:200])
    if max(S)>1.2:
        try: g.wait_for_function('window.__ll&&Object.keys(window.__ll.P).length>='+('8' if len(sys.argv)<=7 else sys.argv[7]),timeout=90000)
        except Exception as e: print('plates',g.evaluate('Object.keys(window.__ll.P).join()'))
    for i,s in enumerate(S):
        g.evaluate('s=>{window.__s=s; __ll.st.s=s; __ll.dirty()}',s)
        if JS: g.evaluate(JS)
        t=time.time(); g.wait_for_timeout(900)
        for _ in range(60):
            if g.evaluate('(()=>{const a=window.__q||0; return new Promise(r=>requestAnimationFrame(()=>r(1)))})()'): break
        g.wait_for_timeout(300); g.screenshot(path='/tmp/pv/s_%d.png'%i,timeout=120000); print('shot',s,'%.1fs'%(time.time()-t))
    for l in log[:20]: print(l)
    b.close()

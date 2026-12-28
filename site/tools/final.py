# opens the finished file from disk: errors, requests, timings, frames while loading
import asyncio,sys,time,cv2,numpy as np
from playwright.async_api import async_playwright
O='/home/claude/og/out/'; F=sys.argv[1] if len(sys.argv)>1 else '/home/claude/og/site/dist/obra-gris.html'; W,H=(int(v) for v in (sys.argv[2] if len(sys.argv)>2 else '1512x827').split('x'))
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(channel='chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=await b.new_page(viewport={'width':W,'height':H}); t0=time.time()
        pg.on('console',lambda m:print('LOG',round(time.time()-t0,1),m.type,m.text[:500]) if 'GPU stall' not in m.text else None); pg.on('pageerror',lambda e:print('ERR',str(e)[:600])); req=[]; pg.on('request',lambda r:req.append(r.url[:90]))
        await pg.add_init_script("window.__T={};const h=document.documentElement;new MutationObserver(()=>{for(const c of ['live','full','plain'])if(document.documentElement?.classList.contains(c)&&!__T[c])__T[c]=performance.now()|0}).observe(document,{subtree:true,attributes:true,attributeFilter:['class']});new PerformanceObserver(l=>{for(const e of l.getEntries())__T[e.name]=e.startTime|0}).observe({type:'paint',buffered:true});")
        await pg.goto('file://'+F,wait_until='commit'); im=[]
        for i in range(300):
            c=await pg.evaluate('document.documentElement.className')
            if i in (3,): await pg.screenshot(path=O+'f0.png',timeout=120000)
            if 'full' in c or 'plain' in c: break
            await pg.wait_for_timeout(400)
        print('class',c,await pg.evaluate('JSON.stringify(__T)'),'dom',await pg.evaluate("(()=>{const n=performance.getEntriesByType('navigation')[0];return [n.domInteractive|0,n.loadEventEnd|0].join()})()")); await pg.wait_for_timeout(2500); await pg.screenshot(path=O+'f1.png',timeout=170000); print('requests',len(req),[r for r in req if not r.startswith(('data:','blob:'))])
        a=cv2.imread(O+'f0.png'); z=cv2.imread(O+'f1.png'); cv2.imwrite(O+'final.jpg',np.hstack([a,z]),[1,88]); await b.close()
asyncio.run(main())

# chips and the wheel dragged with a mouse on the desktop page
import os; ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); TMP=os.environ.get('OUT',ROOT+'/out'); os.makedirs(TMP,exist_ok=True)
import asyncio, cv2, numpy as np
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); g=await b.new_page(viewport=dict(width=1008,height=551)); g.set_default_timeout(600000); R=[]
        g.on('pageerror',lambda e: print('E',str(e)[:600])); g.on('console',lambda m: print('C',m.text[:300]) if m.type=='error' else None); await g.add_init_script('window.__still=1'); await g.goto('http://localhost:8802/dist/dev.html'); await g.evaluate('app.boot')
        await g.evaluate("scrollTo(0,document.querySelector('#contact').getBoundingClientRect().top+scrollY)")
        async def step(n=1,dt=.05):
            await g.evaluate('([n,dt])=>{for(let i=0;i<n;i++){app.flow.live(dt,scrollY,0);} app.frame(0)}',[n,dt])
        async def shot(): R.append(cv2.imdecode(np.frombuffer(await g.screenshot(type='jpeg',quality=90),np.uint8),1))
        await step(3); await shot()
        q=await g.evaluate("[...document.querySelectorAll('.rack i')].map(e=>{const r=e.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]})"); f=await g.evaluate("[...document.querySelectorAll('[data-field]')].map(e=>{const r=e.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height*.6]})")
        await g.mouse.move(*q[1]); await g.mouse.down(); await g.mouse.move(q[1][0]-60,q[1][1]-60,steps=3); await step(4); await g.mouse.move(f[2][0]+20,f[2][1]+12,steps=4); await step(3); await shot(); await g.mouse.up(); await step(4); await shot(); await step(10)
        await g.mouse.click(*f[0]); await step(4); await shot(); await step(10); await shot()
        await g.mouse.click(*f[2]); await step(14); await shot(); print(await g.evaluate("document.querySelector('#mail').href+' '+JSON.stringify([...document.querySelectorAll('[data-field]')].map(e=>e.getAttribute('aria-pressed')))"))
        cv2.imwrite(TMP+'/drag.jpg',np.vstack([np.hstack([cv2.resize(x,(840,459),interpolation=cv2.INTER_AREA) for x in R[k:k+2]]) for k in range(0,6,2)])); await b.close()
asyncio.run(main())

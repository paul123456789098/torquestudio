# the page used like a person would: wheel, anchors, clicks, keys, resize. Real loop, small window
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); TMP=os.environ.get('OUT',ROOT+'/out'); os.makedirs(TMP,exist_ok=True)
import asyncio, cv2, numpy as np, sys
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); g=await b.new_page(viewport=dict(width=900,height=492)); g.set_default_timeout(400000); R=[]; E=[]
        g.on('pageerror',lambda e: E.append(str(e)[:300])); g.on('console',lambda m: E.append(m.text[:200]) if m.type=='error' else None); await g.add_init_script('window.__fast=1'); await g.goto('http://localhost:8802/dist/dev.html'); await g.evaluate('app.boot'); await g.evaluate('()=>{app.lockq=1;app.q=.4;app.todo=null}')
        st=lambda: g.evaluate("({y:Math.round(scrollY),z:app.pins.zone,off:document.querySelector('header').classList.contains('off'),solid:document.querySelector('header').classList.contains('solid'),steps:document.querySelector('.steps').style.visibility,studio:document.querySelector('#studio').style.visibility,screen:document.querySelector('#screen').style.visibility,f1:document.querySelector('#f1').style.transform.slice(0,12)})")
        async def shot(n): R.append(cv2.imdecode(np.frombuffer(await g.screenshot(type='jpeg',quality=85),np.uint8),1)); print(n,await st())
        await g.mouse.move(450,300)
        for i in range(4): await g.mouse.wheel(0,120); await g.wait_for_timeout(300)
        await g.wait_for_timeout(1500); await shot('wheel x4')
        await g.mouse.wheel(0,-100); await g.wait_for_timeout(1500); await shot('back a little')
        await g.evaluate("document.querySelector('nav a[href=\"#week\"]').click()"); await g.wait_for_timeout(9000); await shot('nav Integration')
        await g.evaluate("document.querySelector('nav a[href=\"#partners\"]').click()"); await g.wait_for_timeout(9000); await shot('nav Partners')
        await g.evaluate("document.querySelector('nav a[href=\"#live\"]').click()"); await g.wait_for_timeout(11000); await shot('nav Live dealer (up)')
        c=await g.evaluate("(()=>{const r=document.querySelector('[data-card=\"1\"]').getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]})()"); await g.mouse.move(*c); await g.wait_for_timeout(1500); await shot('hover card'); await g.mouse.click(*c); await g.wait_for_timeout(2500); await shot('turned card')
        await g.keyboard.press('End'); await g.wait_for_timeout(4000); await shot('End key'); await g.keyboard.press('Home'); await g.wait_for_timeout(4000); await shot('Home key')
        await g.evaluate("document.querySelector('nav a[href=\"#faq\"]').click()"); await g.wait_for_timeout(9000); await g.evaluate("document.querySelector('[data-q=\"3\"]').click()"); await g.wait_for_timeout(3500); await shot('answer 4')
        await g.set_viewport_size(dict(width=1100,height=560)); await g.wait_for_timeout(5000); await shot('resized'); print('errors',E)
        h=min(x.shape[0] for x in R); cv2.imwrite(TMP+'/live.jpg',np.vstack([np.hstack([cv2.resize(x,(640,350),interpolation=cv2.INTER_AREA) for x in (R+[np.zeros((350,640,3),np.uint8)]*3)[k:k+3]]) for k in range(0,len(R),3)])); await b.close()
asyncio.run(main())

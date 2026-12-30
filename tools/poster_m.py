# the first picture for tall windows, a little wider than a phone so that a tablet is covered too. Shown while everything loads, the live frame lands on it exactly
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); TMP=os.environ.get('OUT',ROOT+'/out'); os.makedirs(TMP,exist_ok=True); os.makedirs(ROOT+'/bakes/page',exist_ok=True)
import asyncio, cv2, numpy as np
from playwright.async_api import async_playwright
async def main(W=504,H=888,n=20,q=84):
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); g=await b.new_page(viewport=dict(width=W,height=H),device_scale_factor=2); g.set_default_timeout(1800000)
        g.on('pageerror',lambda e: print('E',str(e)[:600])); await g.add_init_script('window.__still=1'); await g.goto('http://localhost:8802/dist/dev.html'); await g.evaluate('app.boot'); await g.add_style_tag(content='header,h1,.lead,#spin{visibility:hidden!important}html{scrollbar-width:none}'); await g.evaluate('()=>{app.pins.hf=2*Math.atan(.30*888/504)*180/Math.PI}')
        for i in range(n+1): await g.evaluate('i=>{app.frame(i);return new Promise(r=>requestAnimationFrame(r))}',i)
        a=cv2.imdecode(np.frombuffer(await g.screenshot(type='png'),np.uint8),1); cv2.imwrite(ROOT+'/bakes/page/poster_m.png',a); cv2.imwrite(ROOT+'/web/data/poster_m.webp',a,[cv2.IMWRITE_WEBP_QUALITY,q]); import os; print(a.shape,os.path.getsize(ROOT+'/web/data/poster_m.webp')//1024,'KB'); await b.close()
asyncio.run(main())

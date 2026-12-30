# the first picture, taken by the page itself at rest: shown while everything loads, and the live frame lands on it exactly
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); TMP=os.environ.get('OUT',ROOT+'/out'); os.makedirs(TMP,exist_ok=True); os.makedirs(ROOT+'/bakes/page',exist_ok=True)
import asyncio, cv2, numpy as np, sys
from playwright.async_api import async_playwright
async def main(W=1985,H=827,n=20):
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); g=await b.new_page(viewport=dict(width=W,height=H),device_scale_factor=2); g.set_default_timeout(1800000)
        g.on('pageerror',lambda e: print('E',str(e)[:600])); await g.add_init_script('window.__still=1'); await g.goto('http://localhost:8802/dist/dev.html'); await g.evaluate('app.boot'); await g.add_style_tag(content='header,h1,.lead,#spin{visibility:hidden!important}html{scrollbar-width:none}')
        for i in range(n+1): await g.evaluate('i=>{app.frame(i);return new Promise(r=>requestAnimationFrame(r))}',i)
        a=cv2.imdecode(np.frombuffer(await g.screenshot(type='png'),np.uint8),1); print(a.shape); cv2.imwrite(ROOT+'/bakes/page/poster.png',a); cv2.imwrite(ROOT+'/web/data/poster.webp',a,[cv2.IMWRITE_WEBP_QUALITY,91]); await b.close()
asyncio.run(main())

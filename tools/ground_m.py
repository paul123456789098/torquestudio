# the two pieces of lit cloth the wheel mirrors, as they lie in the arrangement for tall windows
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); TMP=os.environ.get('OUT',ROOT+'/out'); os.makedirs(TMP,exist_ok=True); os.makedirs(ROOT+'/bakes/page',exist_ok=True)
import asyncio, base64, cv2, numpy as np
from playwright.async_api import async_playwright
D=ROOT+'/web/data/tex/'
PNG='png' in __import__('sys').argv   # only the lossless originals
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); g=await b.new_page(viewport=dict(width=390,height=844)); g.set_default_timeout(600000)
        g.on('pageerror',lambda e: print('E',str(e)[:600])); await g.add_init_script('window.__still=1'); await g.goto('http://localhost:8802/dist/dev.html'); await g.evaluate('app.boot'); o=[]
        for n,s,st in (('ground_m',['live'],0),('ground1b_m',['connect'],0)):
            u=await g.evaluate('([a,b])=>app.groundMap(a,b)',[s,st]); a=cv2.imdecode(np.frombuffer(base64.b64decode(u.split(',')[1]),np.uint8),cv2.IMREAD_COLOR); cv2.imwrite(ROOT+f'/bakes/page/{n}.png',a,[cv2.IMWRITE_PNG_COMPRESSION,9]); PNG or cv2.imwrite(D+n+'.webp',a,[cv2.IMWRITE_WEBP_QUALITY,86]); o.append(cv2.resize(a[::-1],(512,706)))
        cv2.imwrite(TMP+'/gr.jpg',np.hstack(o+[cv2.resize(cv2.imread(D+'ground.webp')[::-1],(512,706))])); await b.close()
asyncio.run(main())

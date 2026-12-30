# the picture shown at once and the live one that replaces it, on tall screens
import os; ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); TMP=os.environ.get('OUT',ROOT+'/out'); os.makedirs(TMP,exist_ok=True)
import asyncio, io
import numpy as np
from PIL import Image
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); S=Image.new('RGB',(2000,760),(70,70,70)); x=0
        for W,H in ((390,844),(360,640),(430,932),(820,1180)):
            c=await b.new_context(viewport=dict(width=W,height=H),device_scale_factor=1,is_mobile=True,has_touch=True); g=await c.new_page(); g.set_default_timeout(600000); await g.add_init_script("window.__asset=()=>new Promise(()=>{});window.__still=1"); await g.goto('http://127.0.0.1:8802/dist/dev.html'); await g.wait_for_timeout(1200); A=Image.open(io.BytesIO(await g.screenshot())).convert('RGB'); await g.close()
            g=await c.new_page(); g.set_default_timeout(600000); await g.add_init_script("window.__still=1"); await g.goto('http://127.0.0.1:8802/dist/dev.html'); await g.evaluate('app.boot'); await g.evaluate('()=>{for(let i=0;i<=12;i++)app.frame(i)}'); await g.wait_for_timeout(200); B=Image.open(io.BytesIO(await g.screenshot())).convert('RGB'); await c.close()
            a=np.asarray(A).astype(int); q=np.asarray(B).astype(int); d=np.abs(a-q); print(W,H,'mean',round(d.mean(),2),'p99',np.percentile(d,99),'max',d.max())
            k=740/H*.62; 
            for m in (A,B,Image.fromarray(np.clip(d*5,0,255).astype(np.uint8))): n=m.resize((int(W*k),int(H*k)),Image.LANCZOS); S.paste(n,(x,10)); x+=n.width+4
            x+=10
        await b.close(); S.crop((0,0,min(2000,x),500)).save(TMP+'/pm.jpg',quality=90)
asyncio.run(main())

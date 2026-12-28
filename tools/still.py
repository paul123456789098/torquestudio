# picture of the resting first coin, taken from the page itself: shown until the live one is ready
import asyncio,base64,os,sys,numpy as np,cv2
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.makedirs(ROOT+'/build',exist_ok=True)
from playwright.async_api import async_playwright
JS='''async()=>{ const E=X.E, s=E.sprites.find(q=>q.on); s.maxAcc=24; for(let i=0;i<40&&s.n<24;i++){ s.draw(); } const y0=s.y; s.y=E.h/2; E.dirty=true; E.frame(); const k=E.dpr, R=s.R*k, c=document.createElement('canvas'); c.width=Math.round(R*3.9); c.height=Math.round(R*2.68); const g=c.getContext('2d',{willReadFrequently:true}); g.drawImage(E.r.domElement, -(s.x*k-c.width/2), -(s.y*k-c.height/2)); return [s.n,s.R,s.x,s.y,c.width,c.height,c.toDataURL('image/png')] }'''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--disable-background-networking','--disable-component-update','--disable-sync','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--no-sandbox'])
        pg=await b.new_page(viewport={'width':1512,'height':827},device_scale_factor=2); pg.on('pageerror',lambda e:print('[e]',str(e)[:400]))
        await pg.goto('http://127.0.0.1:8123/d/index.html')
        for _ in range(600):
            if await pg.evaluate("document.documentElement.classList.contains('first')"): break
            await asyncio.sleep(.2)
        await asyncio.sleep(2); r=await pg.evaluate(JS); print(r[:6]); a=cv2.imdecode(np.frombuffer(base64.b64decode(r[6].split(',')[1]),np.uint8),-1); print(a.shape,a[...,3].max()); cv2.imwrite(ROOT+'/build/still.png',a); await b.close()
asyncio.run(main())
from PIL import Image
Image.open(ROOT+'/build/still.png').save(ROOT+'/assets/still.webp',quality=88,method=6,exact=False)
print(os.path.getsize(ROOT+'/assets/still.webp'))

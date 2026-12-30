# rot.py: turn the phone over in the middle of the page and back
import os; ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); TMP=os.environ.get('OUT',ROOT+'/out'); os.makedirs(TMP,exist_ok=True)
import asyncio, io, json
from playwright.async_api import async_playwright
from PIL import Image, ImageDraw
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); c=await b.new_context(viewport=dict(width=390,height=844),device_scale_factor=1,is_mobile=True,has_touch=True); g=await c.new_page(); g.set_default_timeout(300000); er=[]
        g.on('pageerror',lambda e: er.append(str(e)[:500])); g.on('console',lambda m: er.append(m.text[:300]) if m.type=='error' else None); await g.goto('http://127.0.0.1:8802/dist/dev.html'); await g.evaluate('app.boot'); await g.evaluate('()=>{app.lockq=1;app.q=.5;app.todo=null}'); I=[]
        async def shot(n):
            await g.evaluate('''async()=>{const T=performance.now();while(performance.now()-T<25000){await new Promise(r=>setTimeout(r,250));if(!app.dirty&&app.rest>=2)break}}'''); st=await g.evaluate('({y:+(scrollY/app.L.vh).toFixed(2),m:app.L.m,cls:document.documentElement.className,zone:app.pins.zone,sw:document.documentElement.scrollWidth,iw:innerWidth})'); I.append((n+' '+json.dumps(st)[:60],Image.open(io.BytesIO(await g.screenshot())).convert('RGB'))); print(n,st)
        for y in (4.6,8.6,12.6,18.9):
            await g.set_viewport_size(dict(width=390,height=844)); await g.wait_for_timeout(1500); await g.evaluate('y=>scrollTo(0,y*app.L.vh)',y); await shot(f'tall {y}')
            await g.set_viewport_size(dict(width=844,height=390)); await g.wait_for_timeout(1500); await shot('wide'); await g.set_viewport_size(dict(width=390,height=844)); await g.wait_for_timeout(1500); await shot('back')
        print('errors',er); await b.close(); S=Image.new('RGB',(4*(844+400*2+20)//2,2*860),(70,70,70)); D=ImageDraw.Draw(S)
        x=y=0
        for i in range(0,12,3):
            a,w,k=I[i:i+3]; X=(i//3%2)*1660; Y=(i//3//2)*860; 
            for (n,im),dx in ((a,0),(w,400),(k,1254)): S.paste(im,(X+dx,Y+14)); D.text((X+dx+2,Y),n,fill=(255,255,0))
        S.thumbnail((2000,2000),Image.LANCZOS); S.save(TMP+'/rot.jpg',quality=88); print(S.size)
asyncio.run(main())

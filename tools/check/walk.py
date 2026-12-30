# walk.py name W H n [d] [phone 0|1]: the whole page in n steps, one sheet
import os; ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); TMP=os.environ.get('OUT',ROOT+'/out'); os.makedirs(TMP,exist_ok=True)
import asyncio, sys, io, json
from playwright.async_api import async_playwright
from PIL import Image, ImageDraw
async def main(name,W,H,n,d,ph,url='http://127.0.0.1:8802/dist/dev.html',cols=0):
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); c=await b.new_context(viewport=dict(width=W,height=H),device_scale_factor=d,is_mobile=ph,has_touch=ph); g=await c.new_page(); g.set_default_timeout(900000); er=[]
        g.on('pageerror',lambda e: er.append(str(e)[:400])); g.on('console',lambda m: er.append(m.text[:300]) if m.type=='error' else None); await g.add_init_script('window.__still=1'); await g.goto(url); await g.evaluate('app.boot'); T=await g.evaluate('document.documentElement.scrollHeight/app.L.vh-1'); print('screens',T+1,await g.evaluate('[document.documentElement.scrollWidth,innerWidth]')); I=[]
        for i in range(n):
            y=T*i/(n-1); await g.evaluate('''async y=>{scrollTo(0,y*app.L.vh);for(let i=0;i<8;i++)app.flow.live(.5,scrollY,0);app.frame(0);document.querySelector('header').classList.add('off');await new Promise(r=>requestAnimationFrame(r))}''',y); I.append((y,Image.open(io.BytesIO(await g.screenshot())).convert('RGB')))
        await b.close(); print('errors',er); cols=cols or max(1,round((n*H/W*1.0)**.5)); rows=-(-n//cols); w,h=I[0][1].size; k=min(1,2000/(cols*(w+8)),2600/(rows*(h+20))); S=Image.new('RGB',(int(cols*(w+8)*k),int(rows*(h*k+18))),(70,70,70)); D=ImageDraw.Draw(S)
        for i,(y,m) in enumerate(I): X=int(i%cols*(w+8)*k); Y=int(i//cols*(h*k+18)); S.paste(m.resize((int(w*k),int(h*k)),Image.LANCZOS),(X,Y+16)); D.text((X+3,Y+3),f'{y:.2f}',fill=(255,255,0))
        S.save(TMP+f'/{name}.jpg',quality=88); print(S.size)
a=sys.argv; asyncio.run(main(a[1],int(a[2]),int(a[3]),int(a[4]),float(a[5]) if len(a)>5 else 1,(a[6]!='0') if len(a)>6 else True,cols=int(a[7]) if len(a)>7 else 0))

# ph.py name W H pos… [--d=1.5 --rest=N --js=…]: frames of the phone version, one row picture
import os; ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); TMP=os.environ.get('OUT',ROOT+'/out'); os.makedirs(TMP,exist_ok=True)
import asyncio, sys, json
from playwright.async_api import async_playwright
from PIL import Image, ImageDraw
import io
async def main(name,W,H,ys,d,rest,js,url,pre):
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); c=await b.new_context(viewport=dict(width=W,height=H),device_scale_factor=d,is_mobile=True,has_touch=True); g=await c.new_page(); g.set_default_timeout(900000); seen=set()
        def log(m):
            t=m.text[:1500]
            if 'GPU stall' in t or t in seen or m.type not in('error','warning'): return
            seen.add(t); print('C',m.type,t)
        g.on('console',log); g.on('pageerror',lambda e: print('E',str(e)[:900])); await g.add_init_script('window.__still=1;'+(pre or '')); await g.goto(url,wait_until='load'); await g.evaluate('app.boot')
        print(json.dumps(await g.evaluate('app.L?({n:document.documentElement.scrollHeight/app.L.vh,rem:app.L.rem,f:app.L.f.map(f=>f.map(v=>+(v/app.L.vh).toFixed(2))),p:app.L.p.map(f=>f.map(v=>+(v/app.L.vh).toFixed(2))),y1b:app.L.y1b,sw:document.documentElement.scrollWidth}):document.documentElement.className')))
        if js: print(await g.evaluate(js))
        I=[]
        for y in ys:
            at=await g.evaluate('''async([y,r])=>{const Y=typeof y==="string"?(document.querySelector(y).getBoundingClientRect().top+scrollY):y*app.L.vh;scrollTo(0,Y);for(let i=0;i<8;i++)app.flow.live(.5,scrollY,0);app.frame(0);for(let i=1;i<=r;i++)app.frame(i);await new Promise(r=>requestAnimationFrame(r));return scrollY/app.L.vh}''',[y,rest]); I.append((at,Image.open(io.BytesIO(await g.screenshot(type='png'))).convert('RGB')))
        await b.close(); w,h=I[0][1].size; k=min(1,2000/(len(I)*(w+8))); S=Image.new('RGB',(int(len(I)*(w+8)*k),int(h*k)+18),(70,70,70)); D=ImageDraw.Draw(S)
        for i,(at,im) in enumerate(I): S.paste(im.resize((int(w*k),int(h*k)),Image.LANCZOS),(int(i*(w+8)*k),18)); D.text((int(i*(w+8)*k)+4,3),f'{at:.2f}',fill=(255,255,0))
        S.save(TMP+f'/{name}.jpg',quality=90); print(S.size)
a=sys.argv; o={x[2:].split('=')[0]:x.split('=',1)[1] for x in a if x.startswith('--')}; ys=[float(x) if x.replace('.','').isdigit() else x for x in a[4:] if not x.startswith('--')]
asyncio.run(main(a[1],int(a[2]),int(a[3]),ys,float(o.get('d',1.5)),int(o.get('rest',0)),o.get('js'),o.get('url','http://127.0.0.1:8802/dist/dev.html'),o.get('pre')))

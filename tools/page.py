# page.py out W H y1 y2 ...  : frames of the page at scroll positions (fractions of a screen), software WebGL, one drawn frame each
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); TMP=os.environ.get('OUT',ROOT+'/out'); os.makedirs(TMP,exist_ok=True)
import asyncio, sys, json
from playwright.async_api import async_playwright
OUT=TMP+'/'
async def main(name,W,H,ys,dsf=1.0,rest=0,settle=.5,url='http://localhost:8802/dist/dev.html',js=None):
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        g=await b.new_page(viewport=dict(width=W,height=H),device_scale_factor=dsf); g.set_default_timeout(900000); seen=set()
        def log(m):
            t=m.text[:1400]
            if 'GPU stall' in t or t in seen: return
            seen.add(t); print('C',m.type,t)
        g.on('console',log); g.on('pageerror',lambda e: print('E',str(e)[:600]))
        await g.add_init_script('window.__still=1'); await g.goto(url,wait_until='load'); await g.evaluate('app.boot'); 
        print(json.dumps(await g.evaluate('({h:document.documentElement.scrollHeight/innerHeight,L:Object.fromEntries(Object.entries(app.L).filter(([k,v])=>typeof v!=="object").map(([k,v])=>[k,+(+v).toFixed(4)])),f:app.L.f,p:app.L.p})')))
        if js: print(await g.evaluate(js))
        for i,y in enumerate(ys):
            await g.evaluate('''async([y,r,T])=>{const Y=typeof y==="string"?(document.querySelector(y).getBoundingClientRect().top+scrollY):y*innerHeight;scrollTo(0,Y);if(app.flow)for(let i=0;i<6;i++)app.flow.live(T||.5,scrollY,0);app.frame(0);for(let i=1;i<=r;i++)app.frame(i);await new Promise(r=>requestAnimationFrame(r));}''',[y,rest,settle])
            await g.screenshot(path=OUT+f'{name}{i}.jpg',type='jpeg',quality=88)
        await b.close()
if __name__=='__main__':
    a=sys.argv; o=[x for x in a[4:] if x.startswith('--')]; ys=[float(x) if x.replace('.','').isdigit() else x for x in a[4:] if not x.startswith('--')]
    k={x[2:].split('=')[0]:x.split('=',1)[1] for x in o}; asyncio.run(main(a[1],int(a[2]),int(a[3]),ys,float(k.get('d',1)),int(k.get('rest',0)),float(k.get('t',.5)),js=k.get('js')))

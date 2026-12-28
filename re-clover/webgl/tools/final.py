# the finished file, opened from disk like the reader does: console, requests, real scrolling, screens at rest
import asyncio,sys
from playwright.async_api import async_playwright
F='file:///mnt/user-data/outputs/cloverstone.html'
async def m(w,h,d,out,pts):
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader']); c=await b.new_context(viewport={'width':w,'height':h},device_scale_factor=d,**(dict(is_mobile=True,has_touch=True) if w<=1000 else {})); pg=await c.new_page(); req=[]; con=[]
        pg.on('request',lambda r:req.append(r.url[:90]) if not r.url.startswith(('data:','blob:')) else None); pg.on('console',lambda x:con.append(x.type+' '+x.text[:200]) if 'GPU stall' not in x.text and 'GL Driver' not in x.text else None); pg.on('pageerror',lambda e:con.append('ERR '+str(e)[:300]))
        await pg.goto(F); await pg.wait_for_function("document.documentElement.classList.contains('gl')",timeout=120000); await pg.wait_for_timeout(16000)
        H=await pg.evaluate('document.documentElement.scrollHeight-innerHeight'); print('height',H)
        for i,q in enumerate(pts):
            y=await pg.evaluate(f"(()=>{{const e=document.querySelector('#{q[0]}');return Math.round(Math.min({H},e.getBoundingClientRect().top+scrollY+{q[1]}*innerHeight))}})()") if q[0]!='max' else H
            await pg.evaluate(f'scrollTo(0,{y})'); await pg.wait_for_timeout(int(q[2]*1000) if len(q)>2 else 15000); await pg.screenshot(path=f'{out}{i}.jpg',type='jpeg',quality=88)
        print('requests',sorted(set(req))); print('console',con); await b.close()
a=sys.argv; asyncio.run(m(int(a[1]),int(a[2]),float(a[3]),a[4],[(x.split(',')[0],float(x.split(',')[1]),float(x.split(',')[2]) if x.count(',')>1 else 15) for x in a[5:]]))

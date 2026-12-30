# ref.py outdir url W H dsf rest pos,pos,... [phone]: lossless frames, same state every time
import asyncio, sys, os, time
from playwright.async_api import async_playwright
async def main(out,url,W,H,d,rest,ys,phone):
    os.makedirs(out,exist_ok=True)
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        c=await b.new_context(viewport=dict(width=W,height=H),device_scale_factor=d,**(dict(is_mobile=True,has_touch=True) if phone else {})); g=await c.new_page(); g.set_default_timeout(900000)
        seen=set()
        def log(m):
            t=m.text[:900]
            if 'GPU stall' in t or t in seen or m.type not in('error','warning'): return
            seen.add(t); print('C',m.type,t)
        g.on('console',log); g.on('pageerror',lambda e: print('E',str(e)[:600]))
        await g.add_init_script('window.__still=1'); await g.goto(url,wait_until='load'); await g.evaluate('app.boot')
        for y in ys:
            t=time.time(); f=await g.evaluate('''async([y,r])=>{scrollTo(0,y*app.L.vh);for(let i=0;i<6;i++)app.flow.live(.5,scrollY,0);const t=performance.now();app.frame(0);const gl=app.G.gl;gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,new Uint8Array(4));const a=performance.now()-t;for(let i=1;i<=r;i++)app.frame(i);await new Promise(r=>requestAnimationFrame(r));return a}''',[y,rest])
            await g.screenshot(path=f'{out}/{y:06.2f}.png'); print(f'{y:.2f} {f:.0f} ms',flush=True)
        await b.close()
a=sys.argv; asyncio.run(main(a[1],a[2],int(a[3]),int(a[4]),float(a[5]),int(a[6]),[float(x) for x in a[7].split(',')],len(a)>8))

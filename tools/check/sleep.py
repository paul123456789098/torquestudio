# does the page really do nothing when nothing moves, and does everything wake it up
import asyncio, sys
from playwright.async_api import async_playwright
async def main(url,phone):
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); c=await b.new_context(viewport=dict(width=390,height=844) if phone else dict(width=900,height=490),**(dict(has_touch=True,is_mobile=True,device_scale_factor=1) if phone else {})); g=await c.new_page(); g.set_default_timeout(900000); g.on('pageerror',lambda e: print('E',str(e)[:600])); g.on('console',lambda m: print(m.text[:300]) if m.type=='error' else None)
        await g.add_init_script("(()=>{const P=WebGL2RenderingContext.prototype;window.__d=0;for(const f of ['drawElements','drawArrays','drawElementsInstanced','drawArraysInstanced']){const o=P[f];P[f]=function(...a){window.__d++;return o.apply(this,a)}}const r=requestAnimationFrame;window.__r=0;window.requestAnimationFrame=f=>r(t=>{window.__r++;f(t)})})()")
        await g.goto(url,wait_until='load'); await g.evaluate('app.boot'); await g.wait_for_function('!app.todo'); await g.wait_for_function('app.asleep',timeout=600000); n=await g.evaluate('[__d,__r]'); await g.wait_for_timeout(3000); m=await g.evaluate('[__d,__r,app.asleep]'); print('asleep: draws',m[0]-n[0],'ticks',m[1]-n[1],'in 3 s; still asleep',m[2])
        async def wakes(name,act):
            await g.wait_for_function('app.asleep',timeout=600000); d=await g.evaluate('__d'); await act(); await g.wait_for_timeout(1500); e=await g.evaluate('__d'); print(name,'drew',e-d)
        await wakes('scroll',lambda: g.evaluate('scrollBy(0,40)'))
        if not phone: await wakes('mouse',lambda: g.mouse.move(300,200))
        await wakes('key',lambda: g.keyboard.press('ArrowDown'))
        await wakes('resize',lambda: g.set_viewport_size(dict(width=390,height=800) if phone else dict(width=920,height=500)))
        await b.close()
a=sys.argv; asyncio.run(main(a[1],len(a)>2))

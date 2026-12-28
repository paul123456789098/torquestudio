# final.py file.html : opens the finished file from disk, walks the whole page, reports anything wrong
import sys,asyncio
from playwright.async_api import async_playwright
async def main(f):
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader'])
        for w,h,d in((1512,827,1),(390,760,1)):
            c=await b.new_context(viewport={'width':w,'height':h},device_scale_factor=d); pg=await c.new_page(); bad=[]; req=[]
            pg.on('console',lambda m:bad.append(m.text[:300]) if m.type in('error','warning') and 'GPU stall' not in m.text and 'GL Driver' not in m.text else None); pg.on('pageerror',lambda e:bad.append('ERR '+str(e)[:600])); pg.on('request',lambda r:req.append(r.url[:90]) if not r.url.startswith(('data:','blob:')) else None)
            await pg.goto('file://'+f); await pg.wait_for_function("document.documentElement.classList.contains('gl')||document.documentElement.classList.contains('flat')",timeout=120000); print(w,await pg.evaluate("document.documentElement.className")); await pg.wait_for_timeout(3500)
            H=await pg.evaluate('document.documentElement.scrollHeight'); n=14
            for i in range(n+1):
                await pg.evaluate(f'scrollTo(0,{(H-h)*i/n})'); await pg.wait_for_timeout(1500); await pg.screenshot(path=f'/tmp/f{w}_{i:02d}.jpg',type='jpeg',quality=82)
            print(w,'height',H,'requests',set(req),'problems',bad[:6]); await c.close()
        await b.close()
asyncio.run(main(sys.argv[1]))

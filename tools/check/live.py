# live.py page ms: the page running by itself, frames per second in software (counts matter, times do not)
import asyncio, sys
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); g=await b.new_page(viewport=dict(width=480,height=262)); g.set_default_timeout(600000); seen=set()
        def log(m):
            t=m.text[:500]
            if 'GPU stall' in t or t in seen: return
            seen.add(t); print('C',m.type,t)
        g.on('console',log); g.on('pageerror',lambda e: print('E',str(e)[:700])); await g.goto('http://localhost:8802/dist/'+sys.argv[1]); await g.wait_for_timeout(int(sys.argv[2])); print(await g.evaluate('JSON.stringify({t:document.title.slice(0,1500),y:scrollY,z:app.pins&&app.pins.zone,q:app.q,ready:app.ready,rest:app.rest,cost:app.tune&&app.tune.cost,ref:app.tune&&app.tune.ref})')); await b.close()
asyncio.run(main())

# the page for people who asked for less motion
import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); g=await b.new_page(viewport=dict(width=1008,height=551),reduced_motion='reduce'); g.set_default_timeout(300000)
        g.on('pageerror',lambda e: print('E',str(e)[:400])); g.on('console',lambda m: print('C',m.type,m.text[:200]) if m.type=='error' else None); await g.add_init_script('window.__still=1'); await g.goto('http://localhost:8802/dist/dev.html'); await g.evaluate('app.boot')
        for y in (0,2.7,4.4,6.6): await g.evaluate('y=>{scrollTo(0,y*innerHeight);app.flow.live(.016,scrollY,0);app.pins.live(.016,scrollY);app.frame(0)}',y)
        print('calm',await g.evaluate('[app.calm,app.pins.zone,app.W.ball.spin]')); await b.close()
asyncio.run(main())

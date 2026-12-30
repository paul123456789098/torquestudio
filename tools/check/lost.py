# the graphics context is taken away in the middle of the page
import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); g=await b.new_page(viewport=dict(width=900,height=492),device_scale_factor=.5); g.set_default_timeout(300000); g.on('pageerror',lambda e: print('E',str(e)[:400]))
        await g.goto('http://localhost:8802/dist/dev.html'); await g.evaluate('app.boot'); await g.wait_for_timeout(9500); await g.evaluate('app.S.own=false;scrollTo(0,3000)'); await g.wait_for_timeout(800)
        await g.evaluate("window.__old=1;app.G.gl.getExtension('WEBGL_lose_context').loseContext()"); await g.wait_for_timeout(7000); print(await g.evaluate('[window.__old||0,document.documentElement.className,scrollY,app.ready]')); await b.close()
asyncio.run(main())

# poster.py: the very first frame of the film as a still, shown until the graphics card is ready -> dev/poster.png
import asyncio,base64
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(channel='chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--no-proxy-server'])
        c=await b.new_context(viewport={'width':1512,'height':791},device_scale_factor=2); pg=await c.new_page(); pg.set_default_timeout(900000); pg.on('pageerror',lambda e:print('PAGEERR',str(e)[:600]))
        await pg.goto('http://127.0.0.1:8110/index.html?dev'); await pg.wait_for_function("document.title.startsWith('ready')")
        await pg.evaluate("M.hold=1;M.stay=1;M.keepopen=1;M.op=2;M.open=1"); await pg.evaluate("__go(0,20,0,0)"); print(await pg.evaluate("[M.wy,M.man,M.open]"))
        d=await pg.evaluate("document.querySelector('#film').toDataURL('image/png')"); open('/home/claude/og/film/web/dev/poster.png','wb').write(base64.b64decode(d.split(',')[1])); await b.close()
asyncio.run(main())

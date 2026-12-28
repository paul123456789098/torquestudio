import asyncio,time,sys
from playwright.async_api import async_playwright
F='/home/claude/og/site/dist/obra-gris.html'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(channel='chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=await b.new_page(viewport={'width':920,'height':420}); pg.on('pageerror',lambda e:print('ERR',str(e)[:600]))
        await pg.add_init_script("window.__e=[];addEventListener('scroll',()=>__e.push(scrollY|0));")
        await pg.goto('file://'+F+'?sh=64&nl=4&dry')
        for _ in range(900):
            if 'full' in await pg.evaluate('document.documentElement.className'): break
            await pg.wait_for_timeout(300)
        for k in ('End','Home','End','PageUp','ArrowUp','Home','Space'):
            await pg.keyboard.press(k); t=time.time(); 
            for i in range(3): await pg.wait_for_timeout(700)
            print(k,await pg.evaluate("scrollY/innerHeight|0"),await pg.evaluate("document.activeElement.tagName"),await pg.evaluate("document.documentElement.className"),(await pg.evaluate("__e.splice(0).slice(-6).join()")))
        await b.close()
asyncio.run(main())

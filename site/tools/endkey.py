# keys near the end of the page, finished file
import asyncio,sys
from playwright.async_api import async_playwright
F='/home/claude/og/site/dist/obra-gris.html'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(channel='chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=await b.new_page(viewport={'width':1000,'height':547}); await pg.goto('file://'+F+'?sh=128&nl=2&rest=1',wait_until='commit')
        for _ in range(900):
            if 'full' in await pg.evaluate('document.documentElement.className'): break
            await pg.wait_for_timeout(300)
        async def run(name,pre,key):
            await pg.evaluate('document.activeElement&&document.activeElement.blur(); scrollTo(0,22.4*innerHeight)'); await pg.wait_for_timeout(1200)
            if pre=='click soil': await pg.mouse.click(500,466)
            if pre=='click word': await pg.mouse.click(500,150); await pg.mouse.click(500,466)
            await pg.wait_for_timeout(300); a=await pg.evaluate('scrollY'); await pg.keyboard.press(key); r=[]
            for _ in range(8): await pg.wait_for_timeout(300); r.append(round(await pg.evaluate('scrollY')))
            print(name,pre,key,'from',round(a),r,await pg.evaluate("document.activeElement.tagName+'#'+document.activeElement.id"))
        print('max',await pg.evaluate('document.documentElement.scrollHeight-innerHeight'))
        for pre in ('','click soil','click word'):
            for k in ('End','PageDown','ArrowDown','Space'): await run('',pre,k)
        await b.close()
asyncio.run(main())

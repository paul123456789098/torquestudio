# the last wall in the finished file: click the word, type, look, clear. usage: lastword.py
import asyncio,cv2,numpy as np
from playwright.async_api import async_playwright
O='/home/claude/og/out/'; F='/home/claude/og/site/dist/obra-gris.html'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(channel='chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=await b.new_page(viewport={'width':1200,'height':656}); pg.on('console',lambda m:print('LOG',m.type,m.text[:300]) if m.type=='error' else None); pg.on('pageerror',lambda e:print('ERR',str(e)[:300])); await pg.goto('file://'+F+'?sh=512&nl=8&rest=2',wait_until='commit')
        for _ in range(900):
            if 'full' in await pg.evaluate('document.documentElement.className'): break
            await pg.wait_for_timeout(300)
        im=[]
        async def shot(t): f=O+'tt.png'; await pg.wait_for_timeout(3500); await pg.screenshot(path=f,timeout=170000); a=cv2.imread(f); cv2.putText(a,t,(12,640),0,.7,(0,0,255),2); im.append(a)
        st="[document.activeElement.id,document.querySelector('#open').value,document.querySelector('#mail').getAttribute('href').slice(0,90),scrollY/innerHeight]"
        await pg.evaluate('scrollTo(0,22.4*innerHeight)'); await shot('rest'); print(await pg.evaluate(st))
        await pg.mouse.click(600,190); await shot('clicked'); print(await pg.evaluate(st))
        await pg.keyboard.type('a garden',delay=60); await shot('typed'); print(await pg.evaluate(st))
        for _ in range(8): await pg.keyboard.press('Backspace')
        await pg.keyboard.type('más sombra, y gatos ñ',delay=40); await shot('long'); print(await pg.evaluate(st))
        await pg.evaluate("document.querySelector('#open').value=''; document.querySelector('#open').dispatchEvent(new Event('input'));"); await pg.mouse.click(600,560); await shot('cleared'); print(await pg.evaluate(st))
        await pg.keyboard.press('End'); await shot('end'); print(await pg.evaluate(st))
        cv2.imwrite(O+'typing.jpg',np.vstack([np.hstack(im[i:i+3]) for i in (0,3)]),[1,88]); await b.close()
asyncio.run(main())

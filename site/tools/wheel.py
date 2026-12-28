# real wheel, keys, anchors and rest in the finished file
import asyncio,time,sys
from playwright.async_api import async_playwright
F='/home/claude/og/site/dist/obra-gris.html'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(channel='chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=await b.new_page(viewport={'width':920,'height':420}); pg.on('console',lambda m:print('LOG',m.type,m.text[:400]) if 'GPU stall' not in m.text else None); pg.on('pageerror',lambda e:print('ERR',str(e)[:600]))
        await pg.add_init_script("window.__n=0;const q=requestAnimationFrame.bind(window);window.requestAnimationFrame=f=>q(t=>{window.__n++;f(t)});")
        await pg.goto('file://'+F+'?sh=64&nl=4&dry'); 
        for _ in range(900):
            if 'full' in await pg.evaluate('document.documentElement.className'): break
            await pg.wait_for_timeout(300)
        print('full'); Y=lambda:pg.evaluate('+(scrollY/innerHeight).toFixed(3)')
        async def rest(t):
            t0=time.time(); last=-1; same=0
            while time.time()-t0<60:
                n=await pg.evaluate('__n'); same=same+1 if n==last else 0; last=n
                if same>=4: break
                await pg.wait_for_timeout(300)
            print(t,'y',await Y(),'loop stopped' if same>=4 else 'STILL RUNNING','after',round(time.time()-t0,1),'s frames',last)
        await rest('start'); await pg.mouse.move(460,250)
        for i in range(12): await pg.mouse.wheel(0,120); await pg.wait_for_timeout(30)
        await rest('wheel 12'); await pg.keyboard.press('PageDown'); await rest('pagedown'); await pg.keyboard.press('End'); await rest('end'); await pg.keyboard.press('Home'); await rest('home')
        for k in ('work','years','contact','fly'):
            await pg.evaluate("document.querySelector('.head').style.cssText"); await pg.evaluate(f"document.querySelector('.head nav [data-go={k}]').click()"); await rest('click '+k)
        for i in range(25): await pg.mouse.wheel(0,400 if i%5 else -600); await pg.wait_for_timeout(15)
        await rest('jerky'); await pg.set_viewport_size({'width':1100,'height':620}); await rest('resize'); print(await pg.evaluate('document.documentElement.className+" "+document.documentElement.dataset.sec')); await b.close()
asyncio.run(main())

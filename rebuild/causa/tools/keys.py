# keyboard, scrollbar jumps, wheel and links must all end where they should
import asyncio,os
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--allow-file-access-from-files','--disable-background-networking'])
        pg=await b.new_page(viewport={'width':560,'height':306}); errs=[]; pg.on('pageerror',lambda e: errs.append(str(e)[:300]))
        await pg.goto('file:///home/claude/w/app/dist/dev.html'); await pg.wait_for_function('window.__ready===1',timeout=120000); await pg.wait_for_timeout(1500)
        st=lambda: pg.evaluate("[Math.round(scrollY),Math.round(document.documentElement.scrollHeight-innerHeight),__coin.c|0,__A.s|0]")
        async def go(n,f,w=3500): await f; await pg.wait_for_timeout(w); print(n,await st())
        await pg.mouse.click(280,20); await go('jump 2704',pg.evaluate('scrollTo(0,2704)')); await go('home',pg.keyboard.press('Home')); await go('end',pg.keyboard.press('End'),6000); await go('home',pg.keyboard.press('Home'),6000)
        await pg.mouse.move(280,30); await go('wheel 1200',pg.mouse.wheel(0,1200)); await go('pagedown',pg.keyboard.press('PageDown')); await go('space',pg.keyboard.press('Space')); await go('jump 6000',pg.evaluate('scrollTo(0,6000)')); await go('wheel -9999',pg.mouse.wheel(0,-9999)); await go('jump 3000',pg.evaluate('scrollTo(0,3000)')); await go('jump 0',pg.evaluate('scrollTo(0,0)')); await go('wheel 99999',pg.mouse.wheel(0,99999),5000)
        print(errs); await b.close()
asyncio.run(main())

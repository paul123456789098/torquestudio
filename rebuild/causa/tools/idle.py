import asyncio,sys
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--allow-file-access-from-files','--disable-background-networking'])
        pg=await b.new_page(viewport={'width':560,'height':306}); await pg.add_init_script("window.__n=0;const r=window.requestAnimationFrame;window.requestAnimationFrame=f=>r(t=>{window.__n++;f(t)})")
        await pg.goto('file:///home/claude/w/app/dist/dev.html'); await pg.wait_for_function('window.__ready===1',timeout=120000)
        for y in [float(v) for v in sys.argv[1].split(',')]:
            await pg.evaluate(f'scrollTo(0,{y}*__M.k)'); prev=None; out=[]
            for i in range(9):
                await pg.wait_for_timeout(2000); n=await pg.evaluate('__n'); out.append(n-(prev if prev is not None else n)); prev=n
            print(y,'frames per 2 s:',out,await pg.evaluate('[window.__warm,__coin.c|0,__coin.own]'))
        await b.close()
asyncio.run(main())

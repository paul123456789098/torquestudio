import asyncio,sys,os
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--allow-file-access-from-files','--disable-background-networking'])
        for w,h in ((1512,827),(1280,680),(1728,1000)):
            pg=await b.new_page(viewport={'width':w,'height':h}); await pg.add_init_script('window.__hold=1'); await pg.goto('file:///home/claude/w/app/dist/dev.html'); await pg.wait_for_function('window.__ready===1',timeout=120000)
            print(w,h,await pg.evaluate('__probe(3)')); await pg.close()
        await b.close()
asyncio.run(main())

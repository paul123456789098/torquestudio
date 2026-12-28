import asyncio,sys
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        pg=await b.new_page(viewport={'width':1512,'height':827}); pg.on('pageerror',lambda e:print('ERR',str(e)[:1500])); pg.on('console',lambda m:print('LOG',m.text[:800]) if 'ReadPixels' not in m.text else 0)
        await pg.add_init_script("window.requestAnimationFrame=f=>0")
        await pg.goto('http://127.0.0.1:8802/web/src/index.html?shot=1&d=1&'+sys.argv[1]); await pg.wait_for_function('window.READY',timeout=240000,polling=200)
        print(await pg.evaluate(sys.argv[2])); await b.close()
asyncio.run(main())

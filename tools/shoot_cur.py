import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--no-sandbox','--autoplay-policy=no-user-gesture-required'])
        c=await b.new_context(viewport={'width':1512,'height':827},device_scale_factor=1)
        pg=await c.new_page()
        await pg.goto('http://localhost:8123/obskura.html')
        await pg.wait_for_timeout(3500)
        H=await pg.evaluate('document.documentElement.scrollHeight')
        print('H',H)
        n=16
        for i in range(n):
            y=int((H-827)*i/(n-1))
            await pg.evaluate(f'window.scrollTo(0,{y})')
            await pg.wait_for_timeout(900)
            await pg.screenshot(path=f'shots/cur_{i:02d}.jpg',type='jpeg',quality=80)
        await b.close()
asyncio.run(main())

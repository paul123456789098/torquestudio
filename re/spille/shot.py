# shot.py out.jpg "query" [w h dpr] : opens a page of the dev server and saves what it draws
import asyncio,sys,os
from playwright.async_api import async_playwright
async def main():
    page,out,q=sys.argv[1:4]; w,h,d=(int(sys.argv[4]),int(sys.argv[5]),float(sys.argv[6])) if len(sys.argv)>6 else (1512,827,2)
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--disable-background-networking','--no-first-run',f'--window-size={w},{h+200}'])
        c=await b.new_context(viewport={'width':w,'height':h},device_scale_factor=d); pg=await c.new_page()
        pg.on('console',lambda m: None if 'GPU stall' in m.text else print('C',m.type,m.text[:900])); pg.on('pageerror',lambda e: print('E',str(e)[:600]))
        await pg.goto('http://localhost:8123/'+page+'?'+q)
        for _ in range(240):
            t=await pg.title()
            if t.startswith('ready') or t.startswith('ERR'): break
            await asyncio.sleep(.5)
        print(t); await pg.screenshot(path=out,type='jpeg',quality=90); await b.close()
asyncio.run(main())

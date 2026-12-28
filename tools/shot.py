import sys,asyncio,time
from playwright.async_api import async_playwright
async def main(url,out,w,h,dsf=1):
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--disable-background-networking','--disable-component-update','--disable-sync','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--no-sandbox'])
        pg=await b.new_page(viewport={'width':w,'height':h},device_scale_factor=dsf); pg.on('console',lambda m:print('[c]',m.text[:600])); pg.on('pageerror',lambda e:print('[e]',str(e)[:600]))
        t=time.time(); await pg.goto(url); 
        for _ in range(600):
            ti=await pg.title()
            if ti.startswith('done') or ti.startswith('err'): print(ti); break
            await asyncio.sleep(.5)
        await pg.screenshot(path=out); print('t',round(time.time()-t,1)); await b.close()
a=sys.argv; asyncio.run(main(a[1],a[2],int(a[3]),int(a[4]),float(a[5]) if len(a)>5 else 1))

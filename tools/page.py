# stills of the built page at given scroll positions: page.py url out w h dsf "y1,y2,..." [js]
import sys,asyncio,time
from playwright.async_api import async_playwright
async def main(url,out,w,h,dsf,ys,js,wait):
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--disable-background-networking','--disable-component-update','--disable-sync','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--no-sandbox'])
        pg=await b.new_page(viewport={'width':w,'height':h},device_scale_factor=dsf); pg.on('console',lambda m:print('[c]',m.text[:900])); pg.on('pageerror',lambda e:print('[e]',str(e)[:900]))
        t=time.time(); await pg.goto(url); 
        for _ in range(400):
            ok=await pg.evaluate("document.documentElement.classList.contains('ready')||(window.__log||[]).some(x=>x.startsWith('ERR'))")
            if ok: break
            await asyncio.sleep(.25)
        print('ready',round(time.time()-t,1), await pg.evaluate('window.__log'))
        if js: print(await pg.evaluate(js))
        for i,y in enumerate(ys):
            await pg.evaluate(f"(window.__goto||(y=>window.scrollTo(0,y)))({y})"); await asyncio.sleep(wait)
            await pg.screenshot(path=out.replace('.png',f'_{i}.png'))
        print('t',round(time.time()-t,1)); await b.close()
a=sys.argv; asyncio.run(main(a[1],a[2],int(a[3]),int(a[4]),float(a[5]),[float(x) for x in a[6].split(',')],a[7] if len(a)>7 else '',float(a[8]) if len(a)>8 else 2.5))

import asyncio, sys, json, time
from playwright.async_api import async_playwright
# usage: shot.py url out.png w h [js-to-eval ...]
async def main():
    url,out,w,h=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); js=sys.argv[5:]
    async with async_playwright() as p:
        b=await p.chromium.launch(channel='chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--disable-background-networking'])
        pg=await b.new_page(viewport={'width':w,'height':h}); pg.on('console',lambda m:print('LOG',m.text[:900]) if m.type in('error','warning') and 'GPU stall' not in m.text else None); pg.on('pageerror',lambda e:print('ERR',str(e)[:600]))
        t=time.time(); await pg.goto(url); 
        for _ in range(600):
            ti=await pg.title()
            if ti.startswith('ready') or ti=='fail': break
            await pg.wait_for_timeout(250)
        print(ti,round(time.time()-t,1),'s')
        for i,j in enumerate(js):
            t=time.time(); r=await pg.evaluate(j); print('eval',i,r,round(time.time()-t,1),'s'); await pg.screenshot(path=out.replace('.png',f'_{i}.png'))
        await pg.screenshot(path=out); await b.close()
asyncio.run(main())

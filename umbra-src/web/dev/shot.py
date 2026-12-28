import asyncio,sys
from playwright.async_api import async_playwright
# python shot.py out_prefix "query" "query2" ...
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        for q in sys.argv[2:]:
            d=dict(x.split('=') for x in q.split('&')); w,h=int(d.get('w',1200)),int(d.get('h',656)); s=float(d.get('d',1)); c=await b.new_context(viewport={'width':int(w*s),'height':int(h*s)}); pg=await c.new_page(); logs=[]
            pg.on('console',lambda m:logs.append(m.text[:1500])); pg.on('pageerror',lambda e:logs.append('ERR '+str(e)[:1500]))
            await pg.goto('http://127.0.0.1:8802/web/dev/'+d.get('p','view')+'.html?'+q)
            try: await pg.wait_for_function('window.READY',timeout=240000)
            except Exception as ex: logs.append('TIMEOUT')
            await pg.evaluate("document.querySelector('canvas').style.cssText='width:100vw;height:100vh'")
            await pg.screenshot(path=f"{sys.argv[1]}_{d.get('p','')}{d.get('v','side')}{d.get('t','')}.jpg",type='jpeg',quality=90); print(q,logs[:6]); await c.close()
        await b.close()
asyncio.run(main())

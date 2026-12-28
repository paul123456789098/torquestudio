import asyncio,sys,time
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--no-sandbox','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        pg=await (await b.new_context(viewport={'width':1512,'height':827})).new_page(); bad=[]
        pg.on('console',lambda m: print('LOG',m.type,m.text[:300]) if m.type in('error','warning') and 'GPU stall' not in m.text else None); pg.on('pageerror',lambda e: print('ERR',str(e)[:500])); pg.on('request',lambda r: bad.append(r.url[:80]) if not r.url.startswith(('file:','data:','blob:')) else None)
        t=time.time(); await pg.goto('file://'+sys.argv[1]); print('dom',round(time.time()-t,2))
        for _ in range(300):
            if await pg.evaluate('window.ready||window.err||0'): break
            await pg.wait_for_timeout(100)
        print('ready',round(time.time()-t,2),'err',await pg.evaluate('window.err||""'),'secure',await pg.evaluate('isSecureContext'),'outside',bad[:5]); await pg.wait_for_timeout(9000); await pg.screenshot(path='/home/claude/work/prev/file.jpg',type='jpeg'); print(await pg.evaluate('[O.gate.film,O.face.reel.n,O.face.reel.dead,scrollY].join()')); await b.close()
asyncio.run(main())

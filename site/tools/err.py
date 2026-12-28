import asyncio,sys
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(channel='chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=await b.new_page(viewport={'width':1512,'height':827}); pg.on('console',lambda m:print('LOG',m.type,m.text[:900])); pg.on('pageerror',lambda e:print('ERR',str(e)[:900],(e.stack or '')[:900])); pg.on('requestfailed',lambda r:print('REQ',r.url[:200])); pg.on('response',lambda r:print('RES',r.status,r.url[:120]) if r.status>=400 else None)
        await pg.goto(sys.argv[1]); await pg.wait_for_timeout(6000); print(await pg.evaluate('document.documentElement.className')); await b.close()
asyncio.run(main())

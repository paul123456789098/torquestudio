# opens the finished file from disk and reports errors and any request that leaves it
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); TMP=os.environ.get('OUT',ROOT+'/out'); os.makedirs(TMP,exist_ok=True)
import asyncio, sys
from playwright.async_api import async_playwright
async def main(f,W=1008,H=551):
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); g=await b.new_page(viewport=dict(width=W,height=H)); g.set_default_timeout(600000); R=[]
        g.on('console',lambda m: print('C',m.type,m.text[:300]) if 'GPU stall' not in m.text else None); g.on('pageerror',lambda e: print('E',str(e)[:500])); g.on('request',lambda r: R.append(r.url[:90]) if not r.url.startswith(('data:','blob:','file:')) else None)
        await g.add_init_script('window.__still=1'); await g.goto('file://'+f); await g.evaluate('app.boot'); print('ready',await g.evaluate('!!app.ready'),'outside requests',R); await g.evaluate('app.frame(0)'); await g.screenshot(path=TMP+'/one.jpg',type='jpeg'); await b.close()
asyncio.run(main(sys.argv[1]))

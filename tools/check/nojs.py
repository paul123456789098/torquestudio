# the finished file in a viewer that runs no scripts
import os; ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); TMP=os.environ.get('OUT',ROOT+'/out'); os.makedirs(TMP,exist_ok=True)
import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--no-sandbox'])
        for n,w,h,m in (('nj_m',390,844,True),('nj_d',1512,827,False)):
            c=await b.new_context(viewport=dict(width=w,height=h),device_scale_factor=1,java_script_enabled=False,is_mobile=m); g=await c.new_page(); await g.goto('file://'+ROOT+'/web/dist/LuckyStreak.html'); await g.wait_for_timeout(1500); await g.screenshot(path=TMP+f'/{n}.png',full_page=True); await c.close()
        await b.close()
asyncio.run(main())

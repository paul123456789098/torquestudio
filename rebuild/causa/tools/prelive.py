# before the script runs vs after: the two pictures must sit on each other
import asyncio,cv2,sys,numpy as np
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--allow-file-access-from-files','--disable-background-networking'])
        for w,h in ((1512,827),(1440,810),(1280,680),(1728,1000),(1920,900)):
            c=await b.new_context(viewport={'width':w,'height':h},java_script_enabled=False); pg=await c.new_page(); await pg.goto('file:///home/claude/w/app/dist/dev.html'); await pg.wait_for_timeout(700); await pg.screenshot(path='/home/claude/w/shots/pre.png'); await c.close()
            c=await b.new_context(viewport={'width':w,'height':h}); pg=await c.new_page(); await pg.add_init_script('window.__hold=1'); await pg.goto('file:///home/claude/w/app/dist/dev.html'); await pg.wait_for_function('window.__ready===1',timeout=120000); await pg.evaluate('__settle(0,8)'); await pg.screenshot(path='/home/claude/w/shots/post.png',timeout=280000); await c.close()
            a=cv2.imread('/home/claude/w/shots/pre.png').astype(int);d=cv2.imread('/home/claude/w/shots/post.png').astype(int); e=np.abs(a-d); print(w,h,'mean',e.mean().round(2),'p99',np.percentile(e,99),'max',e.max())
            if w==1512: cv2.imwrite('/home/claude/w/shots/s1.jpg',np.vstack([a,d]).astype(np.uint8))
        await b.close()
asyncio.run(main())

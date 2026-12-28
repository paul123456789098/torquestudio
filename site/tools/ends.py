# top and bottom of the finished page in several windows. usage: ends.py 1000x547,1280x680
import asyncio,sys,cv2,numpy as np
from playwright.async_api import async_playwright
O='/home/claude/og/out/'; F='/home/claude/og/site/dist/obra-gris.html'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(channel='chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); im=[]; pg=await b.new_page(viewport={'width':1512,'height':827}); pg.on('pageerror',lambda e:print('ERR',str(e)[:300])); await pg.goto('file://'+F+'?sh=128&nl=2&rest=1',wait_until='commit')
        for _ in range(900):
            if 'full' in await pg.evaluate('document.documentElement.className'): break
            await pg.wait_for_timeout(300)
        for a in sys.argv[1].split(','):
            W,H=(int(v) for v in a.split('x')); await pg.set_viewport_size({'width':W,'height':H}); await pg.wait_for_timeout(2500)
            for y in (0,99999): await pg.evaluate(f'scrollTo(0,{y})'); await pg.wait_for_timeout(2500); f=O+'e.png'; await pg.screenshot(path=f,timeout=170000); q=cv2.imread(f); q=cv2.resize(q,(1000,round(1000*H/W)),interpolation=cv2.INTER_AREA); q=cv2.copyMakeBorder(q,0,max(0,700-q.shape[0]),0,0,cv2.BORDER_CONSTANT)[:700]; cv2.putText(q,f'{a} {await pg.evaluate("[+(scrollY/innerHeight).toFixed(3),document.documentElement.className]")}',(12,690),0,.7,(0,255,255),2); im.append(q)
        cv2.imwrite(O+'ends.jpg',np.vstack([np.hstack(im[i:i+4]) for i in range(0,len(im)-len(im)%4,4)]),[1,88]); await b.close()
asyncio.run(main())

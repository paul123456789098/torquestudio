# someone in a hurry: wheel or menu right after the first picture. usage: early.py
import asyncio,sys,cv2,numpy as np,time
from playwright.async_api import async_playwright
O='/home/claude/og/out/'; F='/home/claude/og/site/dist/obra-gris.html'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(channel='chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); im=[]
        for what in ('wheel','wheel before live','Work','Contact'):
            pg=await b.new_page(viewport={'width':1000,'height':547}); pg.on('pageerror',lambda e:print('ERR',str(e)[:300])); await pg.goto('file://'+F+'?sh=128&nl=2&rest=1',wait_until='commit'); t0=time.time(); await pg.wait_for_timeout(700)
            for _ in range(900):
                c=await pg.evaluate('document.documentElement.className')
                if 'live' in c or 'before' in what: break
                await pg.wait_for_timeout(50)
            print(what,'live' if 'live' in c else 'not live',round(time.time()-t0,1)); await pg.mouse.move(500,300)
            if what in('Work','Contact'): await pg.evaluate(f"document.querySelector('.head nav [data-go={what.lower()}]').click()")
            for k in range(12):
                if 'wheel' in what:
                    for _ in range(12): await pg.mouse.wheel(0,240); await pg.wait_for_timeout(20)
                f=O+'e.png'; await pg.screenshot(path=f,timeout=170000); a=cv2.imread(f); c=await pg.evaluate('document.documentElement.className'); y=await pg.evaluate('[+(scrollY/innerHeight).toFixed(2),+((document.documentElement.scrollHeight-innerHeight)/innerHeight).toFixed(2)]'); cv2.putText(a,f'{what} +{time.time()-t0:.1f}s y {y[0]} of {y[1]}',(12,530),0,.8,(0,0,255),2); im.append(a); await pg.wait_for_timeout(600 if 'wheel' in what else 1500)
            await pg.close()
        im=[cv2.resize(a,(600,328),interpolation=cv2.INTER_AREA) for a in im]; cv2.imwrite(O+'early.jpg',np.vstack([np.hstack(im[i:i+6]) for i in range(0,len(im),6)]),[1,85]); await b.close()
asyncio.run(main())

# where does the picture end in the window? usage: band.py 1512x827
import asyncio,sys,cv2,numpy as np
from playwright.async_api import async_playwright
O='/home/claude/og/out/'; F='/home/claude/og/site/dist/obra-gris.html'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(channel='chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        for a in sys.argv[1:]:
            W,H=(int(v) for v in a.split('x')); pg=await b.new_page(viewport={'width':W,'height':H}); await pg.goto('file://'+F+'?sh=256&nl=2&rest=1',wait_until='commit')
            for i in range(300):
                c=await pg.evaluate('document.documentElement.className')
                if 'live' in c or 'plain' in c: break
                await pg.wait_for_timeout(300)
            await pg.wait_for_timeout(1500)
            print(a,c,await pg.evaluate("(()=>{ const r=e=>{ const q=document.querySelector(e); if(!q) return null; const b=q.getBoundingClientRect(); return [e,b.left,b.top,b.width,b.height,q.width||0,q.height||0]; }; return [innerWidth,innerHeight,visualViewport.height,document.documentElement.clientHeight,getComputedStyle(document.documentElement).getPropertyValue('--vh'),getComputedStyle(document.documentElement).getPropertyValue('--tqc-h'),r('#gl'),r('#still'),r('.tqc-bar')]; })()"))
            f=O+'band.png'; await pg.screenshot(path=f,timeout=170000); im=cv2.imread(f); rows=im.reshape(im.shape[0],-1).max(1); k=np.where(rows>40)[0]; print('  picture rows',k.min(),k.max(),'of',im.shape[0]); await pg.close()
        await b.close()
asyncio.run(main())

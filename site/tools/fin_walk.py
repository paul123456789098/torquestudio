# the finished file, opened from disk, at a given window: real scrolling, real settling. usage: fin_walk.py 1280x680 p1,p2,... out cols
import asyncio,sys,time,cv2,numpy as np
from playwright.async_api import async_playwright
O='/home/claude/og/out/'; F='/home/claude/og/site/dist/obra-gris.html'; W,H=(int(v) for v in sys.argv[1].split('x')); PS=[float(v) for v in sys.argv[2].split(',')]; out=sys.argv[3]; cols=int(sys.argv[4])
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(channel='chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=await b.new_page(viewport={'width':W,'height':H}); t0=time.time(); pg.on('console',lambda m:print('LOG',m.type,m.text[:300]) if 'GPU stall' not in m.text else None); pg.on('pageerror',lambda e:print('ERR',str(e)[:400])); await pg.goto('file://'+F+'?sh=768&nl=8&rest=3',wait_until='commit')
        for i in range(700):
            c=await pg.evaluate('document.documentElement.className')
            if 'full' in c or 'plain' in c: break
            await pg.wait_for_timeout(300)
        print('ready',round(time.time()-t0),c); im=[]
        for x in PS:
            await pg.evaluate(f'scrollTo(0,{x}*innerHeight)'); n0=-1
            for k in range(60):
                await pg.wait_for_timeout(350); n=await pg.evaluate("(()=>{ const q=performance.now(); return [scrollY/innerHeight,document.querySelector('#gl')?1:0]; })()")
                if k>7: break
            f=O+'fw.png'; await pg.screenshot(path=f,timeout=170000); im.append(cv2.imread(f))
        while len(im)%cols: im.append(np.zeros_like(im[0]))
        cv2.imwrite(O+out+'.jpg',np.vstack([np.hstack(im[k:k+cols]) for k in range(0,len(im),cols)]),[1,88]); print('done',round(time.time()-t0)); await b.close()
asyncio.run(main())

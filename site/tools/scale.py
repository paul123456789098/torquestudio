import asyncio,cv2,numpy as np
from playwright.async_api import async_playwright
O='/home/claude/og/out/'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(channel='chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=await b.new_page(viewport={'width':1512,'height':827},device_scale_factor=2); pg.on('console',lambda m:print('LOG',m.text[:900]) if m.type in('error','warning') and 'GPU stall' not in m.text and '404' not in m.text else None); await pg.goto('http://127.0.0.1:8102/index.html?dev&rest=0&freeze&warm&sh=1024')
        for _ in range(900):
            if 'full' in await pg.evaluate('document.documentElement.className'): break
            await pg.wait_for_timeout(200)
        im=[]
        for y,s,n in ((0,.82,16),(0,1,16),(0,.6,8),(6.4,.82,16),(6.4,1,16),(6.4,.6,8)):
            await pg.evaluate(f"(async()=>{{ scrollTo(0,{y}*innerHeight); await new Promise(r=>setTimeout(r,40)); const S=OG.S,E=OG.E; if(E.q.nl!=={n}) E.disc({n}); S.p=scrollY/innerHeight; const st=OG.state(S.p,S.m,S); S.st=st; OG.dom(st); E.s={s}; OG.render(st); OG.render(st); }})()"); await pg.wait_for_timeout(100); f=O+'sc.png'; await pg.screenshot(path=f,timeout=170000); a=cv2.imread(f); print(y,s,a.shape); im.append(a[700:1100,1700:2550] if y==0 else a[600:1000,600:1450])
        cv2.imwrite(O+'sc.jpg',np.vstack([np.hstack(im[:3]),np.hstack(im[3:])]),[1,92]); await b.close()
asyncio.run(main())

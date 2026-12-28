import asyncio,sys,cv2,numpy as np
from playwright.async_api import async_playwright
O='/home/claude/og/out/'; x=float(sys.argv[1]); V=sys.argv[2].split(';;'); W,H=int(sys.argv[3]),int(sys.argv[4]); crop=[float(v) for v in sys.argv[5].split(',')] if len(sys.argv)>5 else [0,0,1,1]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(channel='chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=await b.new_page(viewport={'width':W,'height':H},device_scale_factor=float(__import__('os').environ.get('DPR','1'))); pg.on('console',lambda m:print('LOG',m.text[:400]) if m.type=='error' and '404' not in m.text else None); await pg.goto('http://127.0.0.1:8102/index.html?dev&rest=0&freeze&sh=1024')
        for _ in range(900):
            c=await pg.evaluate('document.documentElement.className')
            if 'full' in c: break
            await pg.wait_for_timeout(200)
        r=[]
        for v in V:
            print(await pg.evaluate(f"(async()=>{{ scrollTo(0,{x}*innerHeight); await new Promise(r=>setTimeout(r,60)); const S=OG.S,E=OG.E; S.p=scrollY/innerHeight; const st=OG.state(S.p,S.m,S); S.st=st; OG.dom(st); let out=''; {v}; for(let k=0;k<9;k++){{ OG.render(st); if(k>0&&E.settled) break; }} return out; }})()")); f=O+'g.png'; await pg.wait_for_timeout(80); await pg.screenshot(path=f,timeout=170000); a=cv2.imread(f); h,w=a.shape[:2]; r.append(a[int(crop[1]*h):int(crop[3]*h),int(crop[0]*w):int(crop[2]*w)])
        cv2.imwrite(O+'dbg.jpg',np.hstack(r),[1,92]); await b.close()
asyncio.run(main())

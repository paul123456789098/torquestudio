import asyncio,sys,cv2,numpy as np
from playwright.async_api import async_playwright
O='/home/claude/og/out/'; PS=[float(x) for x in sys.argv[1].split(',')]; V=eval(sys.argv[2]); W,H=907,496
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(channel='chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=await b.new_page(viewport={'width':W,'height':H}); await pg.goto('http://127.0.0.1:8102/index.html?dev&rest=0&sh=1024')
        for _ in range(900):
            c=await pg.evaluate('document.documentElement.className')
            if 'full' in c: break
            await pg.wait_for_timeout(200)
        rows=[]
        for x in PS:
            await pg.evaluate(f"(async()=>{{ scrollTo(0,{x}*innerHeight); await new Promise(r=>setTimeout(r,60)); const S=OG.S; S.p=scrollY/innerHeight; const st=OG.state(S.p,S.m,S); S.st=st; OG.dom(st); OG.render(st); OG.render(st); }})()"); r=[]
            for v in V:
                await pg.evaluate(f"(()=>{{ const E=OG.E,c={{...OG.S.st.cam}}; const v={v}; c.ev=(c.ev??.8)+v[0]; c.cdl=v[1]; c.bloom=v[2]; E.post(E.rt.t,c); }})()"); f=O+'g.png'; await pg.screenshot(path=f); r.append(cv2.imread(f))
            rows.append(np.vstack(r) if len(PS)>1 else np.hstack(r))
        cv2.imwrite(O+'grade.jpg',np.hstack(rows) if len(PS)>1 else rows[0],[1,90]); await b.close()
asyncio.run(main())

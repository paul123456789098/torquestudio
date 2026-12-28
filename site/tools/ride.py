import asyncio,cv2,numpy as np
from playwright.async_api import async_playwright
O='/home/claude/og/out/'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(channel='chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=await b.new_page(viewport={'width':1100,'height':602}); pg.on('console',lambda m:print('LOG',m.type,m.text[:600]) if m.type=='error' and '404' not in m.text else None); pg.on('pageerror',lambda e:print('ERR',str(e)[:600],(e.stack or '')[:500]))
        await pg.goto('http://127.0.0.1:8102/index.html?dev&rest=0&freeze&sh=1024')
        for _ in range(900):
            if 'full' in await pg.evaluate('document.documentElement.className'): break
            await pg.wait_for_timeout(200)
        im=[]
        for (a,z) in (('0','OG.P0.work+.34'),('OG.P0.years+.02','1'),('OG.P0.work+1.35','OG.P0.last')):
            await pg.evaluate(f"(async()=>{{ const S=OG.S; const p0={a},p1={z}; scrollTo(0,p0*innerHeight); await new Promise(r=>setTimeout(r,50)); S.p=p0; const st=OG.state(p0,[0,0],S); S.st=st; OG.dom(st); S.ride={{p0,p1,ms:1000,t0:1}}; }})()")
            for x in (.02,.30,.42,.52,.62,.78):
                await pg.evaluate(f"OG.ride(1+{x}*1000)"); await pg.evaluate(f"OG.ride(1+{x}*1000)"); await pg.wait_for_timeout(60); f=O+'rd.png'; await pg.screenshot(path=f,timeout=170000); im.append(cv2.resize(cv2.imread(f),(550,301),interpolation=cv2.INTER_AREA))
            await pg.evaluate("OG.ride(1+1001)"); print('end',await pg.evaluate("JSON.stringify([OG.S.ride,scrollY/innerHeight,OG.S.p])"))
        cv2.imwrite(O+'ride.jpg',np.vstack([np.hstack(im[i:i+6]) for i in (0,6,12)]),[1,88]); await b.close()
asyncio.run(main())

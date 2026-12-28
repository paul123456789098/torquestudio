# live renders of the reference cameras next to the Cycles previews
import asyncio,sys,json,time,os,cv2,numpy as np
from playwright.async_api import async_playwright
Z=sys.argv[1].split(','); W,H=756,413; O='/home/claude/og/out/'; n=int(sys.argv[2]) if len(sys.argv)>2 else 2
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(channel='chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        rows=[]
        for z in Z:
            pg=await b.new_page(viewport={'width':W,'height':H}); pg.on('console',lambda m:print('LOG',m.text[:700]) if m.type in('error','warning') and 'GPU stall' not in m.text and '404' not in m.text else None); await pg.goto(f'http://127.0.0.1:8102/dev.html?z={z}'); 
            for _ in range(400):
                t=await pg.title()
                if t.startswith('ready') or t=='fail': break
                await pg.wait_for_timeout(200)
            k=await pg.evaluate(f"A.ix.zones['{z}'].refs.length")
            for i in range(k):
                if z=='a1' and i!=1: continue
                r=await pg.evaluate(f"ref('{z}',{i},{n})"); f=O+f'rt_{z}_{i}.png'; await pg.screenshot(path=f); a=cv2.imread(f); r2=O+f'{z}_ref{i}.png'; c=cv2.imread(r2) if os.path.exists(r2) else cv2.imread(O+f'pv_{z}_{i}.jpg'); c=np.zeros_like(a) if c is None else cv2.resize(c,(W,H),interpolation=cv2.INTER_AREA); rows.append(np.hstack([a,c]))
            await pg.close()
        cv2.imwrite(O+'sheet.jpg',np.vstack(rows),[1,87]); print('rows',len(rows)); await b.close()
asyncio.run(main())

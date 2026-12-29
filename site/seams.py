# looks for thin lines right across the page, where two scenes meet: seams.py W H [level] [scale]
import asyncio,sys,io
import numpy as np
from PIL import Image
from playwright.async_api import async_playwright
W,H=int(sys.argv[1]),int(sys.argv[2]); LV=int(sys.argv[3]) if len(sys.argv)>3 else 0; D=float(sys.argv[4]) if len(sys.argv)>4 else 1; PH=W<900 and H>W
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--no-sandbox','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required']); kw=dict(viewport={'width':W,'height':H},device_scale_factor=D)
        if PH: kw.update(is_mobile=True,has_touch=True)
        pg=await (await b.new_context(**kw)).new_page(); pg.on('pageerror',lambda e: print('ERR',str(e)[:300])); await pg.goto('http://localhost:8130/site/dev.html?manual')
        for _ in range(400):
            if await pg.evaluate('window.ready||window.err||0'): break
            await pg.wait_for_timeout(100)
        await pg.evaluate('lv=>{window.T=0; window.step=(n,dt)=>{for(let i=0;i<n;i++){T+=dt*1000; O.tick(T)}}; O.gate.end(); O.st.lv=lv; O.st.pace=()=>{}}',LV)
        sec=await pg.evaluate('Object.fromEntries(["gate","drop","face","twin","keep","fall","list","end"].map(k=>[k,O[k].y0]))'); mx=await pg.evaluate('document.documentElement.scrollHeight-innerHeight'); n=0
        # only places where a border is in sight
        ys=set()
        for k in('drop','face','twin','keep','fall','list','end'):
            for i in range(1,12): ys.add(round(sec[k]-H*i/12+i*.37,2))
        for y in sorted(v for v in ys if 0<v<mx):
            await pg.evaluate('([y,o])=>{O.S.mx=innerWidth*.6;O.S.my=innerHeight*.5;O.S.over=o;O.S.touch=!o;O.go(y,true);step(5,.05)}',[y,not PH]); await pg.wait_for_timeout(20)
            a=np.asarray(Image.open(io.BytesIO(await pg.screenshot(type='png'))).convert('L'),dtype=np.float32); n+=1
            up=a[1:-1]-a[:-2]; dn=a[1:-1]-a[2:]; same=np.where(np.sign(up)==np.sign(dn),np.minimum(np.abs(up),np.abs(dn)),0); med=np.median(same,axis=1); sh=(same>5).mean(axis=1)
            for r in np.where((med>3.5)&(sh>.55))[0][:3]:
                k=[q for q,v in sorted(sec.items(),key=lambda t:t[1]) if v<=y+1][-1]; print(f'line at {k}+{y-sec[k]:.1f} row {r+1} of {a.shape[0]} strength {med[r]:.1f} share {sh[r]:.2f}')
        print('looked at',n,'places',W,H,'level',LV,'scale',D); await b.close()
asyncio.run(main())

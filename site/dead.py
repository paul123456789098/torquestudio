# where does the page stand still while it is being scrolled: dead.py W H step out.json
# the page is walked down in even steps, each time it comes to rest, the pointer does not move and the grain is held. what is left is what the hand itself moves
import asyncio,sys,json,io,time
import numpy as np
from PIL import Image
from playwright.async_api import async_playwright
W,H,ST=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]); out=sys.argv[4]; PH=W<820; Q=sys.argv[5] if len(sys.argv)>5 else ''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--no-sandbox','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required']); kw=dict(viewport={'width':W,'height':H},device_scale_factor=.5 if not PH else 1)
        if PH: kw.update(is_mobile=True,has_touch=True)
        pg=await (await b.new_context(**kw)).new_page(); pg.on('pageerror',lambda e: print('ERR',str(e)[:300])); await pg.goto('http://localhost:8130/site/dev.html?manual')
        for _ in range(400):
            if await pg.evaluate('window.ready||window.err||0'): break
            await pg.wait_for_timeout(100)
        await pg.evaluate('()=>{window.T=0; window.step=(n,dt)=>{for(let i=0;i<n;i++){T+=dt*1000; O.tick(T)}}; window.hush=()=>{for(const k of ["gate","drop","face","twin","keep","fall","list","end"]){const v=O[k]; if(!v) continue; for(const q of [v,v.pj,v.mon,v.reel]) if(q&&q.tick!==undefined){q.tick=0;q.beat=-1}}}}')
        await pg.evaluate('O.gate.end()'); mx=await pg.evaluate('document.documentElement.scrollHeight-innerHeight'); sec=await pg.evaluate('Object.fromEntries(["gate","drop","face","twin","keep","fall","list","end"].filter(k=>O[k]&&O[k].y0!==undefined).map(k=>[k,O[k].y0]))')
        A,B=(0,mx) if not Q else [int(v) for v in Q.split(',')]
        prev=None; res=[]; y=A
        while y<=B:
            await pg.evaluate('([y,o])=>{O.S.mx=innerWidth*.6;O.S.my=innerHeight*.5;O.S.over=o;O.S.touch=!o;O.go(y,true);step(9,.05);hush();step(1,.05)}',[y,not PH]); await pg.wait_for_timeout(30)
            await pg.evaluate('()=>{hush();step(1,.05)}'); im=np.asarray(Image.open(io.BytesIO(await pg.screenshot(type='jpeg',quality=94))).convert('RGB').resize((W//5,H//5),Image.BOX),dtype=np.float32)
            if prev is not None:
                d=np.abs(im-prev).max(2); res.append((y,float(d.mean()),float((d>5).mean()),float((d>16).mean())))
            prev=im; y+=ST
        json.dump(dict(max=mx,sec=sec,res=res,step=ST),open(out,'w')); await b.close(); print('len',mx,'steps',len(res),sec)
asyncio.run(main())

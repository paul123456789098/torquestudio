# walk down the page and take a picture every so often: tour.py outprefix W H D step [from] [to]
import asyncio, sys, json, time
from playwright.async_api import async_playwright
out,W,H,D,st=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]),float(sys.argv[5]); a0=float(sys.argv[6]) if len(sys.argv)>6 else 0; a1=float(sys.argv[7]) if len(sys.argv)>7 else 1e9
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--no-sandbox','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        pg=await (await b.new_context(viewport={'width':W,'height':H},device_scale_factor=D)).new_page(); pg.on('pageerror',lambda e: print('ERR',str(e)[:500])); await pg.goto('http://localhost:8130/site/dev.html?manual')
        for _ in range(400):
            if await pg.evaluate('window.ready||window.err||0'): break
            await pg.wait_for_timeout(200)
        await pg.evaluate('()=>{window.T=0; window.step=(n,dt)=>{for(let i=0;i<n;i++){T+=dt*1000; O.tick(T)}}; O.gate.end(); O.S.over=false}')
        mx=await pg.evaluate('document.documentElement.scrollHeight-innerHeight'); print('height',mx, await pg.evaluate('JSON.stringify({gate:[O.gate.y0,O.gate.len],hand:O.hand.y0,face:O.face.y0,twin:[O.twin.y0,O.twin.len],walk:O.walk.y0,tow:[O.tow.y0,O.tow.len],list:O.list.y0,end:O.end.y0})')); y=a0*H; k=0
        while y<=min(mx,a1*H)+1:
            await pg.evaluate('y=>{O.go(y,true); step(12,.05)}',y)
            for _ in range(5): await pg.wait_for_timeout(70); await pg.evaluate('step(5,.05)')
            await pg.wait_for_timeout(500 if True else 0); await pg.screenshot(path=f'{out}{k:02d}.jpg',type='jpeg',quality=88); print(k,round(y/H,2),end=' '); k+=1; y+=st*H
        await b.close()
asyncio.run(main())

# a run of consecutive moments: seq.py W H D prefix y0 dy n [dt]
import asyncio,sys
from playwright.async_api import async_playwright
W,H,D=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]); pre=sys.argv[4]; y0=sys.argv[5]; dy=float(sys.argv[6]); n=int(sys.argv[7]); dt=float(sys.argv[8]) if len(sys.argv)>8 else 1/60
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--no-sandbox','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=await (await b.new_context(viewport={'width':W,'height':H},device_scale_factor=D)).new_page(); await pg.goto('http://localhost:8130/site/dev.html?manual')
        for _ in range(400):
            if await pg.evaluate('window.ready||window.err||0'): break
            await pg.wait_for_timeout(100)
        await pg.evaluate('()=>{window.T=0; window.step=(n,dt)=>{for(let i=0;i<n;i++){T+=dt*1000; O.tick(T)}}; O.gate.end()}')
        s=y0.replace('+','-').split('-'); base=await pg.evaluate(f'O.{s[0]}.y0'); off=float(y0[len(s[0]):]); 
        for k in range(12): await pg.evaluate(f'O.go({base+off},true);step(2,.05)'); await pg.wait_for_timeout(60)
        for i in range(n): await pg.evaluate(f'O.go({base+off+dy*(i+1)},true);step(1,{dt})'); await pg.wait_for_timeout(40); await pg.screenshot(path=f'{pre}{i:03d}.jpg',type='jpeg',quality=92)
        await b.close()
asyncio.run(main())

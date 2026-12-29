# every half-way picture of a take, one after another: what the eye gets between two real ones
# mid.py gate gate+3060 0 71 prefix [frac] [W H]
import asyncio, sys, time
from playwright.async_api import async_playwright
sec,y,a,b,pre=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]; fr=float(sys.argv[6]) if len(sys.argv)>6 else .5; W,H=(int(sys.argv[7]),int(sys.argv[8])) if len(sys.argv)>8 else (1008,551)
async def main():
    async with async_playwright() as p:
        br=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--no-sandbox','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required'])
        c=await br.new_context(viewport={'width':W,'height':H}); pg=await c.new_page(); pg.on('pageerror',lambda e: print('ERR',str(e)[:600])); await pg.goto('http://localhost:8130/site/dev.html?manual')
        for _ in range(400):
            if await pg.evaluate('window.ready||window.err||0'): break
            await pg.wait_for_timeout(250)
        await pg.evaluate('()=>{window.T=0; window.step=(n,dt)=>{for(let i=0;i<n;i++){T+=dt*1000; O.tick(T)}}; O.gate.end()}'); await pg.add_style_tag(content='body>*:not(canvas):not(script){visibility:hidden!important}canvas{visibility:visible!important}')
        s,o=y.replace('-','+-').split('+',1); await pg.evaluate('([s,o])=>{O.go(O[s].y0+o,true); O.S.over=false}',[s,float(o)])
        await pg.evaluate("([s])=>{const v=O[s].pj; Object.defineProperty(v,'lull',{get:()=>0,set:()=>{}}); v.T.find=()=>window.FI}",[sec])
        for i in range(a,b):
            await pg.evaluate('v=>{window.FI=v}',i+fr)
            for k in range(8): await pg.evaluate('()=>step(2,.05)'); await pg.wait_for_timeout(25)
            for k in range(40):
                if await pg.evaluate("([s,v])=>{const g=O[s].pj.got; return Math.abs(g.i+g.f-v)<.01&&!!(g.m||g.two)}",[sec,i+fr]): break
                await pg.evaluate('()=>step(2,.05)'); await pg.wait_for_timeout(60)
            await pg.screenshot(path=f'{pre}{i:03d}.jpg',type='jpeg',quality=90)
        await br.close()
asyncio.run(main())

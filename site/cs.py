# pictures of the page at given places, waiting until the film has opened there
# cs.py W H D prefix '[{"y":"gate+0","mx":..,"my":..,"o":"name"}]'  y: number or section+offset (section start from O.*)
import asyncio, sys, json, time, os
from playwright.async_api import async_playwright
W,H,D=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]); pre=sys.argv[4]; S=json.loads(sys.argv[5]); URL=sys.argv[6] if len(sys.argv)>6 else 'http://localhost:8130/site/dev.html?manual'; seen=[]
def log(m):
    t=m.text
    if m.type in('error','warning') and 'GPU stall' not in t and len(seen)<8: seen.append(t); print('LOG',m.type,t[:1800])
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--no-sandbox','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required'])
        kw=dict(viewport={'width':W,'height':H},device_scale_factor=D)
        if W<820: kw.update(is_mobile=True,has_touch=True)
        c=await b.new_context(**kw); pg=await c.new_page(); pg.on('console',log); pg.on('pageerror',lambda e: print('ERR',str(e)[:1200])); t0=time.time(); (await pg.add_init_script('delete window.VideoDecoder')) if os.environ.get('NOVD') else None; await pg.goto(URL)
        for _ in range(400):
            if await pg.evaluate('window.ready||window.err||0'): break
            await pg.wait_for_timeout(250)
        e=await pg.evaluate('window.err||""')
        if e: print('FAIL',e); await b.close(); return
        print('boot',round(time.time()-t0,1)); await pg.evaluate('()=>{window.T=0; window.step=(n,dt)=>{for(let i=0;i<n;i++){T+=dt*1000; O.tick(T)}}; O.gate.end()}')
        for s in S:
            if 'js' in s:
                r=await pg.evaluate(s['js']); 
                if r is not None: print('  js',str(r)[:3000])
            if 'y' in s: await pg.evaluate('''v=>{const m=/^([a-z]+)([+-][0-9.]+)?$/.exec(v); const y=m? (m[1]==='max'?1e7:O[m[1]].y0)+parseFloat(m[2]||0) : +v; O.go(y,true)}''',str(s['y']))
            await pg.evaluate('([x,y])=>{O.S.mx=x;O.S.my=y;O.S.over=x>=0;O.S.touch=false}',[s.get('mx',-1),s.get('my',-1)])
            for k in range(s.get('n',14)): await pg.evaluate('([n,dt])=>step(n,dt)',[2,s.get('dt',.05)]); await pg.wait_for_timeout(s.get('w',70))
            if s.get('o'): await pg.screenshot(path=pre+s['o']+'.jpg',type='jpeg',quality=90)
        await b.close(); print('done',round(time.time()-t0,1))
asyncio.run(main())

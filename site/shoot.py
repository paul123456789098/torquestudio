# drive the page by its own clock: python3 shoot.py '{"w":1512,"h":827,"d":1,"shots":[{"o":"a.jpg","y":0,"mx":700,"my":400,"n":30}]}'
import asyncio, sys, json, time
from playwright.async_api import async_playwright
a=json.loads(sys.argv[1]); seen=[]
def log(m):
    t=m.text
    if m.type in('error','warning') and 'GPU stall' not in t and len(seen)<6: seen.append(t); print('LOG',m.type,t[:1500])
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--no-sandbox','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required'])
        c=await b.new_context(viewport={'width':a.get('w',1512),'height':a.get('h',827)},device_scale_factor=a.get('d',1)); pg=await c.new_page(); pg.on('console',log); pg.on('pageerror',lambda e: print('ERR',str(e)[:900]))
        t0=time.time(); await pg.goto(a.get('url','http://localhost:8130/site/dev.html?manual'))
        for _ in range(400):
            if await pg.evaluate('window.ready||window.err||0'): break
            await pg.wait_for_timeout(250)
        e=await pg.evaluate('window.err||""')
        if e: print('FAIL',e); await b.close(); return
        print('boot',round(time.time()-t0,1)); await pg.evaluate('()=>{window.T=0; window.step=(n,dt)=>{for(let i=0;i<n;i++){T+=dt*1000; O.tick(T)}}}')
        if a.get('pre'): await pg.evaluate(a['pre'])
        for s in a['shots']:
            t=time.time()
            if 'js' in s: 
                r=await pg.evaluate(s['js']); 
                if r is not None: print('  js',str(r)[:3000])
            if 'y' in s: await pg.evaluate('y=>{O.go(y,true)}',s['y'])
            await pg.evaluate('([x,y])=>{O.S.mx=x;O.S.my=y;O.S.over=x>=0}',[s.get('mx',-1),s.get('my',-1)]); await pg.evaluate('([n,dt])=>step(n,dt)',[s.get('n',2),s.get('dt',.5)])
            if s.get('rest'): await pg.evaluate('n=>step(n,.016)',s['rest'])
            if s.get('o'): await pg.screenshot(path=s['o'],type='jpeg',quality=90); print(s['o'],round(time.time()-t,1))
        await b.close()
asyncio.run(main())

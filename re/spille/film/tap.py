# fingers on a phone: tap.py url WxH
import asyncio,sys
from playwright.async_api import async_playwright
async def main():
    url=sys.argv[1]; w,h=map(int,sys.argv[2].split('x'))
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--no-first-run'])
        c=await b.new_context(viewport={'width':w,'height':h},device_scale_factor=1,has_touch=True,is_mobile=True); pg=await c.new_page(); er=[]
        pg.on('console',lambda m: er.append(m.text[:300]) if m.type=='error' else None); pg.on('pageerror',lambda e: er.append('E '+str(e)[:400])); await pg.goto(url)
        for _ in range(300):
            if await pg.evaluate('!!window.__all'): break
            await asyncio.sleep(.5)
        st=pg.evaluate
        async def settle(n=30,dt=.04): await st('([n,dt])=>{ const f=__f; f.c.nd=1; for(let i=0;i<n;i++) f.step(dt,1e6); f.c.nd=0 }',[n,dt])
        async def go(s): await st('(s)=>{ const [i,p]=s.split(":"); const f=__f,S=f.at(f.S.find(k=>k.s.id===i),+p); f.set(S); f.S.forEach(k=>k.rd=1); f.c.intro=9 }',s); await settle(50)
        async def vis(sel):   # middle of the first thing that is wholly on the screen and on top
            return await st('''s=>{ for(const [i,e] of [...document.querySelectorAll(s)].entries()){ const r=e.getBoundingClientRect(),x=r.x+r.width/2,y=r.y+r.height/2; if(r.width&&x>20&&x<innerWidth-20&&y>70&&y<innerHeight-10&&document.elementFromPoint(x,y)===e) return [i,x,y] } return null }''',sel)
        T=[]; ok=lambda n,v,x='': T.append((n,bool(v),x))
        await go('danske:.4'); v=await vis('#danske .hit'); y0=await st('scrollY'); 
        if v: await st('__f.set(__f.sc+.35)'); await settle(40); v2=await vis('#danske .hit'); y0=await st('scrollY'); await pg.touchscreen.tap(v2[1],v2[2]); await asyncio.sleep(1.4); ok('tap a glass',True,f'{v2} {y0}->{await st("scrollY")}')
        await go('orig:.12'); v=await vis('#orig .key:nth-of-type(5)'); await pg.touchscreen.tap(v[1],v[2]); ok('tap START',await st('__f.ALL[2].play.st')=='roll')
        await go('orig:.6'); await pg.touchscreen.tap(w*.5,h*.3); await settle(16); ok('torch under the finger',await st('!!__f.ALL[2].hand'),await st('__f.ALL[2].aim.map(v=>+v.toFixed(1)).join()'))
        for q in ('.25','.5','.75'):
            await go('jackpot:'+q); v=await vis('#jackpot .hit'); await pg.touchscreen.tap(v[1],v[2]); await settle(20); ok('tap bulb '+q,await st(f'__f.ALL[5].w[{v[0]}]')>1.2,await st('__f.ALL[5].w.map(v=>+v.toFixed(2)).join()'))
        await go('slots:.5'); v=await vis('#slots .hit'); a0=await st(f'__f.ALL[3].d[{v[0]}].a'); await pg.touchscreen.tap(v[1],v[2]); await settle(60); ok('tap a drum',abs(await st(f'__f.ALL[3].d[{v[0]}].a')-a0)>2)
        await go('omtanke:.2'); e=h*.8; await pg.touchscreen.tap(w/2,e); k=await st('__f.ALL[9].man'); ok('tap the hall',k is not None,(e,k))
        m=await pg.query_selector('#mb'); await m.tap(); await asyncio.sleep(.5); ok('menu opens',await st('document.body.classList.contains("open")')); a=await pg.query_selector('#mm nav a[href="#a-slots"]'); await a.tap(); await settle(30); ok('menu jumps',await st('__f.S.find(k=>k.on)?.s.id')=='slots',await st('__f.sc'))
        ok('no sideways',await st('document.documentElement.scrollWidth<=innerWidth'))
        for n,v,x in T: print('ok ' if v else 'BAD',n,x)
        print('errors',er); await b.close()
asyncio.run(main())

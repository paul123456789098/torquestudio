# hands on the page: presses, drags, hovers, menu, keyboard. act.py page WxH[@dpr] [up]
import asyncio,sys,time
from playwright.async_api import async_playwright
async def main():
    url=sys.argv[1]; w,h=map(int,sys.argv[2].split('x')); 
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--no-first-run'])
        c=await b.new_context(viewport={'width':w,'height':h},device_scale_factor=1); pg=await c.new_page(); er=[]; rq=[]
        pg.on('console',lambda m: er.append(m.text[:300]) if m.type=='error' else None); pg.on('pageerror',lambda e: er.append('E '+str(e)[:400])); pg.on('request',lambda r: rq.append(r.url[:80]) if not r.url.startswith(('data:','blob:','file:','http://localhost')) else None)
        await pg.goto(url)
        for _ in range(300):
            if await pg.evaluate('!!window.__all'): break
            await asyncio.sleep(.5)
        st=lambda js: pg.evaluate(js)
        async def settle(n=30,dt=.04): await pg.evaluate('([n,dt])=>{ const f=__f; f.c.nd=1; for(let i=0;i<n;i++) f.step(dt,1e6); f.c.nd=0 }',[n,dt])
        async def go(s): await pg.evaluate('(s)=>{ const [i,p]=s.split(":"); const f=__f,S=f.at(f.S.find(k=>k.s.id===i),+p); f.set(S); f.S.forEach(k=>k.rd=1); f.c.intro=9 }',s); await settle(50)
        T=[]; ok=lambda n,v,x='': T.append((n,bool(v),x))
        # machine
        await go('orig:.12'); k=await pg.query_selector_all('#orig .key'); bx=await k[4].bounding_box(); cr0=await st('__f.ALL[2].play.cr'); await pg.mouse.move(bx['x']+bx['width']/2,bx['y']+bx['height']/2); await pg.mouse.down(); await pg.mouse.up(); s=await st('__f.ALL[2].play.st'); ok('START',s=='roll',s); await settle(120); ok('reels stop',(await st('__f.ALL[2].play.st')) in('idle','win'),await st('__f.ALL[2].play.cr'))
        bx=await k[0].bounding_box(); await pg.mouse.click(bx['x']+bx['width']/2,bx['y']+bx['height']/2); ok('HOLD',await st('__f.ALL[2].play.r[0].held')); 
        # torch
        await go('orig:.6'); await pg.mouse.move(w*.62,h*.42); await settle(20); ok('torch in hand',await st('!!__f.ALL[2].hand'),await st('__f.ALL[2].aim.map(v=>+v.toFixed(1)).join()'))
        # glasses
        await go('danske:.4'); q=await pg.query_selector_all('#danske .hit'); bx=await q[1].bounding_box(); await pg.mouse.move(bx['x']+bx['width']*.7,bx['y']+bx['height']*.7); await settle(40); ok('glass by hover',abs(await st('__f.ALL[1].f')-1)<.2,await st('__f.ALL[1].f')); y0=await st('scrollY'); await pg.mouse.click(bx['x']+bx['width']*.7,bx['y']+bx['height']*.7); await asyncio.sleep(1.2); ok('glass by click',abs(await st('scrollY')-y0)>20,f"{y0}->{await st('scrollY')}")
        await go('slots:.5'); q=await pg.query_selector_all('#slots .hit'); bx=await q[2].bounding_box(); a0=await st('__f.ALL[3].d[2].a'); await pg.mouse.click(bx['x']+bx['width']/2,bx['y']+bx['height']/2); await settle(60); ok('drum spins',abs(await st('__f.ALL[3].d[2].a')-a0)>2,await pg.evaluate('document.querySelector("#slots .now").innerText.replace(/\\n/g,", ")'))
        await go('kigger:.4'); q=await pg.query_selector('#kigger .hit'); bx=await q.bounding_box(); d0=await st('__f.ALL[4].dr[0]'); cx,cy=bx['x']+bx['width']/2,bx['y']+bx['height']/2; await pg.mouse.move(cx,cy); await pg.mouse.down(); await pg.mouse.move(cx+120,cy+20,steps=5); await pg.mouse.up(); ok('mirror turns',abs(await st('__f.ALL[4].dr[0]')-d0)>.2)
        await go('jackpot:.5'); q=await pg.query_selector_all('#jackpot .hit'); bx=await q[3].bounding_box(); await pg.mouse.move(bx['x']+bx['width']/2,bx['y']+bx['height']/2); await settle(30); ok('bulb by hover',(await st('__f.ALL[5].w[3]'))>1.1,await st('__f.ALL[5].w.map(v=>+v.toFixed(2)).join()'))
        await go('bonus:.3'); q=await pg.query_selector('#bonus .hit'); bx=await q.bounding_box(); cx,cy=bx['x']+bx['width']/2,bx['y']+bx['height']/2; await pg.mouse.move(cx+20,cy); await pg.mouse.down(); await pg.mouse.move(cx+14,cy+14,steps=4); await pg.mouse.move(cx,cy+20,steps=4); await pg.mouse.up(); v=await st('__f.ALL[6].set'); ok('knob by hand',v is not None and v>200,v); await q.focus(); await pg.keyboard.press('ArrowRight'); v2=await st('__f.ALL[6].set'); ok('knob by key',v2 is not None and v2>v,v2)
        await go('kamp:.5'); await settle(20); ok('paper link',True,await pg.evaluate('document.querySelector("#kamp .hit").textContent')); q=await pg.query_selector_all('#kamp .day'); 
        if await q[5].bounding_box(): await q[5].click(); await asyncio.sleep(1.5); await settle(60); ok('day list',(await st('__f.ALL[7].kI'))==5,await pg.evaluate('document.querySelector("#kamp .hit").textContent'))
        await go('omtanke:.9'); await pg.mouse.click(w*.8,h*.35); await settle(40); ok('hall by click',(await st('__f.ALL[9].man'))==0,await st('__f.ALL[9].k')); lk=await pg.evaluate('''()=>[...document.querySelectorAll('#omtanke a')].map(a=>{const r=a.getBoundingClientRect(),e=document.elementFromPoint(r.x+r.width/2,r.y+r.height/2);return e===a?0:a.textContent}).filter(Boolean)'''); ok('footer links reachable',not lk,lk)
        # menu
        m=await pg.query_selector('#mb'); up=await m.is_visible()
        if up: await m.click(); await asyncio.sleep(.5); await (await pg.query_selector('#mm nav a[href="#a-kamp"]')).click()
        else: await (await pg.query_selector('#top nav a[href="#a-kamp"]')).click()
        await settle(40); ok('menu',abs(await st('__f.sc')-(await st('__f.S[7].a+.34')))<.05,await st('__f.sc')); ok('no sideways',await st('document.documentElement.scrollWidth<=innerWidth'))
        for n,v,x in T: print('ok ' if v else 'BAD',n,x)
        print('errors',er,'requests',rq); await b.close()
asyncio.run(main())

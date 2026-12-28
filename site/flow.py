# press everything on the live page (real clock, software drawing): flow.py [url] [w h]
import asyncio, sys, time
from playwright.async_api import async_playwright
U=sys.argv[1] if len(sys.argv)>1 else 'http://localhost:8130/site/dev.html'; W=int(sys.argv[2]) if len(sys.argv)>2 else 1280; H=int(sys.argv[3]) if len(sys.argv)>3 else 720; bad=[]
def ok(n,v,x=''): print(('ok  ' if v else 'BAD ')+n,x); (None if v else bad.append(n))
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--no-sandbox','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required'])
        c=await b.new_context(viewport={'width':W,'height':H}); pg=await c.new_page(); er=[]; pg.on('pageerror',lambda e: er.append(str(e)[:300])); pg.on('console',lambda m: er.append(m.text[:200]) if m.type=='error' and '404' not in m.text else None)
        await pg.goto(U)
        for _ in range(400):
            if await pg.evaluate('window.ready||window.err||0'): break
            await pg.wait_for_timeout(200)
        ev=pg.evaluate; sl=pg.wait_for_timeout
        async def till(js,ms=20000):
            t=time.time()
            while time.time()-t<ms/1000:
                if await ev(js): return True
                await sl(120)
            return False
        ok('film ends', await till("()=>O.gate.film==='end'",60000))
        await pg.mouse.move(W/2,H/2); await pg.mouse.wheel(0,100); ok('first wheel opens the slot', await till("()=>O.gate.slot>20"))
        await pg.click('nav a[href="#frames"]'); ok('Frames link', await till("()=>Math.abs(O.S.y-O.gate.y0-O.gate.T.first)<3"), await ev("()=>O.S.y"))
        ok('labels shown', await ev("()=>[...document.querySelectorAll('#frames li')].filter(l=>l.style.display==='block').length>0"))
        await pg.mouse.move(W/2+260,H/2); ok('line follows the pointer', await till(f"()=>Math.abs(O.gate.line-{W/2+260})<3"), await ev("()=>O.gate.line"))
        x0=await ev("()=>O.S.y"); await pg.mouse.move(W/2+200,H-60); await pg.mouse.down(); await pg.mouse.move(W/2+100,H-60,steps=6); await pg.mouse.move(W/2-100,H-60,steps=8); await pg.mouse.up(); await sl(900); ok('belt pulled by hand', (await ev("()=>O.S.y"))>x0+60, (await ev("()=>O.S.y"))-x0)
        x0=await ev("()=>O.S.y"); await pg.mouse.wheel(300,0); await sl(1200); ok('sideways swipe', (await ev("()=>O.S.y"))>x0+60)
        await pg.click('nav a[href="#frames"]'); await till("()=>Math.abs(O.S.y-O.gate.y0-O.gate.T.first)<3"); await pg.mouse.move(W/2,H/2); await pg.mouse.click(W/2,H/2); ok('tray opens the product', await till("()=>O.item.to===1&&O.item.d.id==='nulla'"), await ev("()=>location.hash"))
        await sl(2500); ok('its pictures are there', await till("()=>[...document.querySelectorAll('#item .iph img')].every(i=>i.complete&&i.naturalWidth>50)",8000)); await pg.keyboard.press('ArrowRight'); ok('next by key', await till("()=>O.item.d.id==='kastel'",4000)); await sl(1500)
        await pg.click('#item [data-add]'); ok('added', await till("()=>document.querySelector('#hd [data-bag], #hd .bag, #hd button').textContent.includes('1')",5000), await ev("()=>document.querySelector('#hd').innerText.replace(/\\s+/g,' ')"))
        await pg.keyboard.press('Escape'); ok('Esc closes', await till("()=>!O.item.to&&document.querySelector('#item').hidden",30000))
        await ev("()=>[...document.querySelectorAll('#hd button,#hd a')].find(e=>/Bag/.test(e.textContent)).click()"); ok('bag opens', await till("()=>O.bag.to===1")); await sl(2500); print('    bag text:', (await ev("()=>document.querySelector('#bag').innerText.replace(/\\s+/g,' ')"))[:260])
        await pg.keyboard.press('Escape'); ok('bag closes', await till("()=>!O.bag.to&&document.querySelector('#bag').hidden",30000))
        for h in ('face','batch','list'):
            await pg.click(f'nav a[href="#{h}"]'); await sl(300); ok(h+' link', await till(f"()=>{{const r=document.querySelector('#{h}').getBoundingClientRect(); return Math.abs(r.top)<innerHeight*.5&&Math.abs(O.S.y-scrollY)<2}}"), await ev("()=>Math.round(O.S.y)")); await sl(600)
        await pg.click('#em'); await pg.keyboard.type('nope'); await pg.keyboard.press('Enter'); await sl(700); print('    after a wrong email:', await ev("()=>document.querySelector('#list').innerText.replace(/\\s+/g,' ').slice(0,200)"))
        await pg.fill('#em',''); await pg.keyboard.type('me@torque.es'); await pg.keyboard.press('Enter'); await sl(3500); print('    after submit:', await ev("()=>document.querySelector('#list').innerText.replace(/\\s+/g,' ').slice(0,200)"))
        await pg.set_viewport_size({'width':W-140,'height':H-60}); await sl(1500); ok('resize keeps the place', await ev("()=>{const r=document.querySelector('#list').getBoundingClientRect(); return r.top<innerHeight&&r.bottom>0}"), await ev("()=>document.querySelector('#list').getBoundingClientRect().top"))
        await sl(300); await pg.keyboard.press('End'); ok('End key', await till("()=>scrollY+innerHeight>document.documentElement.scrollHeight-4")); await pg.keyboard.press('Home'); ok('Home key', await till("()=>scrollY<4"))
        ok('no sideways scroll', await ev("()=>document.documentElement.scrollWidth<=innerWidth")); ok('no errors', not er, er[:3]); print('BAD:',bad or 'none'); await b.close()
asyncio.run(main())

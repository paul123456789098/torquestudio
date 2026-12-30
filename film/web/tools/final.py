# final.py file.html [w h]: the finished file from disk, by hand: wheel, keys, drag, typing, menu, resize. pictures go to /tmp/f_*.jpg
import asyncio,sys,time,os
from playwright.async_api import async_playwright
async def main():
    f=sys.argv[1]; w,h=(int(sys.argv[2]),int(sys.argv[3])) if len(sys.argv)>3 else (1512,827); n=0
    async with async_playwright() as p:
        B=await p.chromium.launch(channel='chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--no-proxy-server','--allow-file-access-from-files']); C=await B.new_context(viewport={'width':w,'height':h}); pg=await C.new_page(); pg.set_default_timeout(240000); req=[]; SC=os.environ.get('SC','.4')
        pg.on('console',lambda m:print('LOG',m.type,m.text[:300]) if m.type in('error','warning') and 'GPU stall' not in m.text else None); pg.on('pageerror',lambda e:print('PAGEERR',str(e)[:600])); pg.on('request',lambda r:req.append(r.url[:80]) if not r.url.startswith(('data:','file:','blob:')) else None)
        t=time.time(); await pg.goto('file://'+f+('?dev' if SC!='1' else '')); 
        for _ in range(2000):
            if await pg.evaluate("document.documentElement.classList.contains('shown')"): break
            await pg.wait_for_timeout(100)
        print('first picture %.1fs'%(time.time()-t))
        if SC!='1': await pg.evaluate('M.scale='+SC+';M.sim=1')

        async def shot(k):
            nonlocal n; await pg.screenshot(path='/tmp/f_%02d_%s.jpg'%(n,k),type='jpeg',quality=88); print('shot',n,k,await pg.evaluate('+(scrollY/(innerHeight-document.querySelector(".tqc-bar").offsetHeight)).toFixed(2)')); n+=1
        await pg.wait_for_timeout(2500); await shot('start')
        for _ in range(1500):
            if await pg.evaluate("window.__all===1"): break
            await pg.wait_for_timeout(200)
        print('all %.1fs'%(time.time()-t))
        await pg.mouse.move(w*.8,h*.4); await pg.wait_for_timeout(2500); await shot('sun')
        await pg.mouse.wheel(0,120); await pg.wait_for_timeout(1500); await shot('click1')
        for k in range(8): await pg.mouse.wheel(0,240); await pg.wait_for_timeout(120)
        await pg.wait_for_timeout(2500); await shot('wheel')
        await pg.keyboard.press('Home'); await pg.wait_for_function('scrollY<2',timeout=60000); await pg.wait_for_timeout(2500)
        await pg.click('nav a[data-go=day]'); await pg.wait_for_timeout(6000); await shot('menu_day')
        for k in range(3): await pg.keyboard.press('ArrowRight'); await pg.wait_for_timeout(1800)
        await pg.wait_for_timeout(2500); await shot('right3')
        await pg.mouse.move(w*.7,h*.5); await pg.mouse.down(); 
        for k in range(12): await pg.mouse.move(w*.7-k*40,h*.5); await pg.wait_for_timeout(60)
        await pg.mouse.up(); await pg.wait_for_timeout(3500); await shot('drag')
        await pg.evaluate("document.querySelector('nav a[data-go=work]').click()"); await pg.wait_for_timeout(6500); await shot('work')
        await pg.mouse.move(w*.6,h*.5); await pg.mouse.down()
        for k in range(12): await pg.mouse.move(w*.6-k*25,h*.5); await pg.wait_for_timeout(60)
        await pg.mouse.up(); await pg.wait_for_timeout(4500); await shot('lamp_drag')
        await pg.evaluate("document.querySelector('nav a[data-go=years]').click()"); await pg.wait_for_timeout(5000)
        for k in range(8): await pg.mouse.wheel(0,200); await pg.wait_for_timeout(150)
        await pg.wait_for_timeout(5000); await shot('years')
        await pg.evaluate("document.querySelector('nav a[data-go=contact]').click()"); await pg.wait_for_timeout(6000); await shot('contact')
        await pg.mouse.wheel(0,-900); await pg.wait_for_timeout(4000); await pg.click('#open'); await pg.keyboard.type('balcony',delay=60); await pg.wait_for_timeout(5000); await shot('typed')
        await pg.set_viewport_size({'width':1280,'height':680}); await pg.wait_for_timeout(5000); await shot('resized')
        await pg.evaluate("document.querySelector('.again').click()"); await pg.wait_for_timeout(5000); await shot('again')
        print('outside requests',req); await B.close()
asyncio.run(main())

# the page as a visitor gets it: real clock, wheel, touch. live.py url WxH [touch]
import asyncio,sys
from playwright.async_api import async_playwright
async def main():
    url=sys.argv[1]; w,h=map(int,sys.argv[2].split('x')); T=len(sys.argv)>3
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--no-first-run'])
        c=await b.new_context(viewport={'width':w,'height':h},device_scale_factor=1,has_touch=T,is_mobile=T); pg=await c.new_page(); er=[]
        pg.on('console',lambda m: er.append(m.text[:300]) if m.type=='error' else None); pg.on('pageerror',lambda e: er.append('E '+str(e)[:400]))
        await pg.goto(url); await asyncio.sleep(6); print('t',await pg.evaluate('[__f.c.t.toFixed(1),__f.sc,!!window.__all,__f.S.map(k=>k.ok?1:0).join("")].join(" ")'))
        if T:
            cl=await c.new_cdp_session(pg)
            for i in range(26):
                await cl.send('Input.synthesizeScrollGesture',{'x':w//2,'y':int(h*.7),'yDistance':-int(h*.95),'speed':3000}); await asyncio.sleep(.12)
        else:
            await pg.mouse.move(w//2,h//2)
            for i in range(120): await pg.mouse.wheel(0,220); await asyncio.sleep(.05)
        await asyncio.sleep(3); print('after',await pg.evaluate('[scrollY,(document.documentElement.scrollHeight-innerHeight),__f.sc.toFixed(2),__f.c.t.toFixed(1),__f.S.map(k=>k.on?1:0).join("")].join(" ")')); print('errors',er); await b.close()
asyncio.run(main())

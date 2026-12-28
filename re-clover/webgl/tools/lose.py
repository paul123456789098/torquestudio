# phone: graphics lost and given back, turned on its side and back, opened on its side, no letterSpacing in canvas
import asyncio
from playwright.async_api import async_playwright
U='http://localhost:8011/site/index.html?ds=.5'
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader'])
        async def ctx(w,h): 
            c=await b.new_context(viewport={'width':w,'height':h},device_scale_factor=1,is_mobile=True,has_touch=True); pg=await c.new_page(); er=[]; pg.on('pageerror',lambda e:er.append(str(e)[:300])); pg.on('console',lambda x:er.append(x.text[:160]) if x.type=='error' and '404' not in x.text else None); return c,pg,er
        c,pg,er=await ctx(390,760); w=pg.wait_for_timeout; K=lambda:pg.evaluate("document.documentElement.className")
        await pg.goto(U); await pg.wait_for_function("document.documentElement.classList.contains('gl')",timeout=120000); await w(7000)
        await pg.evaluate("scrollTo(0,document.querySelector('#process').offsetTop+innerHeight*1.2)"); await w(4000); await pg.screenshot(path='/home/claude/w/shots/l0.jpg',type='jpeg'); h0=await pg.evaluate('document.documentElement.scrollHeight')
        await pg.evaluate('__lose(900)'); await w(300); print('lost: class',repr(await K()),'height kept',h0==await pg.evaluate('document.documentElement.scrollHeight')); await pg.screenshot(path='/home/claude/w/shots/l1.jpg',type='jpeg')
        await pg.wait_for_function("document.documentElement.classList.contains('gl')",timeout=60000); await w(9000); s=await pg.evaluate('__live()'); print('back: class',repr(await K()),'acc',s['acc'],'maps',len(s['maps']),'tx',len(s['tx']),'scroll',await pg.evaluate('scrollY')); await pg.screenshot(path='/home/claude/w/shots/l2.jpg',type='jpeg')
        await pg.evaluate("scrollTo(0,0)"); await w(1500); cd=await c.new_cdp_session(pg); await cd.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':250,'y':430}]})
        for i in range(8): await cd.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':250-16*i,'y':430}]}); await w(25)
        s=await pg.evaluate('__live()'); print('one hand after the rebuild: spin',[round(x,2) for x in s['spin']]); await cd.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]})
        await pg.set_viewport_size({'width':760,'height':390}); await w(1200); print('on its side:',repr(await K()),await pg.evaluate('document.documentElement.scrollWidth')); await pg.screenshot(path='/home/claude/w/shots/l3.jpg',type='jpeg')
        await pg.set_viewport_size({'width':390,'height':760}); await w(3500); print('turned back:',repr(await K())); await pg.screenshot(path='/home/claude/w/shots/l4.jpg',type='jpeg'); print('errors',er); await c.close()
        c,pg,er=await ctx(760,390); await pg.goto(U); await pg.wait_for_timeout(1500); print('opened on its side:',repr(await pg.evaluate("document.documentElement.className"))); await pg.set_viewport_size({'width':390,'height':760}); await pg.wait_for_function("document.documentElement.classList.contains('gl')",timeout=60000); await pg.wait_for_timeout(5000); await pg.screenshot(path='/home/claude/w/shots/l5.jpg',type='jpeg'); print('then turned:',repr(await pg.evaluate("document.documentElement.className")),er); await c.close()
        c,pg,er=await ctx(390,760); await pg.add_init_script("delete CanvasRenderingContext2D.prototype.letterSpacing;delete Uint8Array.fromBase64;delete window.requestIdleCallback"); await pg.goto(U); await pg.wait_for_function("document.documentElement.classList.contains('gl')",timeout=120000); await pg.wait_for_timeout(7000); await pg.evaluate("scrollTo(0,document.querySelector('#about').offsetTop-60)"); await pg.wait_for_timeout(5000); await pg.screenshot(path='/home/claude/w/shots/l6.jpg',type='jpeg'); print('old Safari paths:',er); await b.close()
asyncio.run(m())

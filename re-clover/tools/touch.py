# phone: real touch events. vertical swipe scrolls, sideways drag takes the object under the finger
import asyncio
from playwright.async_api import async_playwright
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader']); c=await b.new_context(viewport={'width':390,'height':760},device_scale_factor=1,is_mobile=True,has_touch=True,user_agent='Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1'); pg=await c.new_page(); er=[]
        pg.on('pageerror',lambda e:er.append(str(e)[:400])); pg.on('console',lambda x:er.append(x.text[:200]) if x.type=='error' and '404' not in x.text else None)
        cd=await c.new_cdp_session(pg); w=pg.wait_for_timeout; L=lambda:pg.evaluate('__live()')
        async def drag(a,b,n=8,dt=30,hold=0):
            await cd.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':a[0],'y':a[1]}]})
            for i in range(1,n+1): await cd.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':a[0]+(b[0]-a[0])*i/n,'y':a[1]+(b[1]-a[1])*i/n}]}); await w(dt)
            if hold: await w(hold)
            r=await L(); await cd.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]}); return r
        await pg.goto('http://localhost:8011/site/index.html?ds=.5'); await pg.wait_for_function("document.documentElement.classList.contains('gl')",timeout=120000); await w(9000); s=await L(); print('ready',s['raf'],s['acc'],'lv',s['lv'],'maps',len(s['maps']),'tx',len(s['tx']),await pg.evaluate("[innerWidth,document.querySelector('#gl').width]"))
        s=await drag((250,430),(120,440)); print('sideways on the clover: spin',[round(x,2) for x in s['spin']],'scroll',await pg.evaluate('scrollY')); await w(2500); s=await L(); print('comes back',[round(x,2) for x in s['spin']])
        await drag((200,560),(200,260)); await w(900); y=await pg.evaluate('scrollY'); s=await L(); print('vertical swipe: scroll',round(y),'spin',[round(x,2) for x in s['spin']])
        for i in range(4): await drag((200,620),(200,140),6,16); await w(250)
        await w(800); print('after swipes',round(await pg.evaluate('scrollY')),(await L())['raf'])
        # stone turns
        y=await pg.evaluate("document.querySelector('#process').offsetTop+innerHeight*1.4"); await pg.evaluate(f'scrollTo(0,{y})'); await w(1500); await drag((120,380),(280,330)); await w(1200); print('stone turn',(await L())['dbg'][2],'scroll kept',round(await pg.evaluate('scrollY')-y))
        # loupe
        y=await pg.evaluate("(()=>{const r=document.querySelector('[data-a=s0]').getBoundingClientRect();return r.top+scrollY+r.height/2})()"); await pg.evaluate(f'scrollTo(0,{y}-300)'); await w(2000); q=await pg.evaluate("(()=>{const r=document.querySelector('[data-a=s0]').getBoundingClientRect();return [r.left+r.width/2+.46*r.width/2,r.top+r.height/2+.40*r.height/2]})()"); s=await L(); print('leaves on materials',[round(x,2) for x in s['ST']['land']]); await drag(q,(q[0]-120,q[1]-70)); await w(500); print('loupe',(await L())['lens'][0])
        # portrait
        y=await pg.evaluate("(()=>{const r=document.querySelector('[data-a=t0]').getBoundingClientRect();return r.top+scrollY+r.height/2})()"); await pg.evaluate(f'scrollTo(0,{y}-330)'); await w(1500); await drag((110,330),(210,340)); await w(700); print('portrait',(await L())['blk'][0])
        # tap a service, menu, form
        await pg.evaluate("document.querySelector('#sl li:nth-child(4)').scrollIntoView({block:'center'})"); await w(1200); await pg.tap('#sl li:nth-child(4) button'); await w(900); s=await L(); print('service tap',s['act'],await pg.evaluate("document.querySelector('#sd h3').textContent"))
        await pg.evaluate("scrollBy(0,-120)"); await w(700); print('header',repr(s['hs'])); await pg.tap('#mb'); await w(700); print('menu',await pg.evaluate("document.documentElement.classList.contains('mo')")); await pg.tap('#hd nav a[href="#cases"]'); await w(2600); print('menu closed',not await pg.evaluate("document.documentElement.classList.contains('mo')"),'cases at',round(await pg.evaluate("document.querySelector('#cases h2').getBoundingClientRect().top")))
        await pg.evaluate("document.querySelector('[name=first]').scrollIntoView({block:'center'})"); await w(900); await pg.tap('[name=first]'); await pg.keyboard.type('Nastia',delay=60); await w(2500); s=await L(); print('name',s['nm'])
        await w(6000); s=await L(); print('rest',s['raf'],s['acc'],'errors',er); await b.close()
asyncio.run(m())

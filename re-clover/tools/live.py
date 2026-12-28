import asyncio,json,time
from playwright.async_api import async_playwright
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader']); c=await b.new_context(viewport={'width':1200,'height':656},device_scale_factor=1); pg=await c.new_page()
        pg.on('console',lambda m:print('C',m.type,m.text[:400]) if 'GPU stall' not in m.text and 'GL Driver' not in m.text else None); pg.on('pageerror',lambda e:print('ERR',str(e)[:900])); w=pg.wait_for_timeout
        await pg.goto('http://localhost:8012/site/index.html?dp=.5'); await pg.wait_for_function("document.title=='ready'",timeout=60000); print('ready')
        await w(2500); await pg.mouse.move(150,420); await w(1200); print('hover left'); await pg.screenshot(path='/tmp/l0.jpg',type='jpeg',quality=80)
        for i in range(10): await pg.mouse.wheel(0,140); await w(50)
        await w(1500); print('scroll',await pg.evaluate('scrollY'),'hd',await pg.evaluate("document.querySelector('#hd').className")); await pg.screenshot(path='/tmp/l1.jpg',type='jpeg',quality=80); await pg.mouse.wheel(0,-60); await w(700); print('up',await pg.evaluate("document.querySelector('#hd').className"))
        for k in ('about','process','industries','services','cases','team','blog'):
            await pg.mouse.wheel(0,-30); await w(500); await pg.click(f'#hd nav a[href="#{k}"]'); await w(3600); print(k,await pg.evaluate("scrollY"),await pg.evaluate(f"Math.round((document.querySelector('#{k} h2')||document.querySelector('#{k}')).getBoundingClientRect().top)"),await pg.evaluate("JSON.stringify(__film.film.stats)"))
        await pg.evaluate("document.querySelector('#fm').scrollIntoView({block:'center'})"); await w(1500); await pg.click('[name=first]'); await pg.keyboard.type('Alex',delay=90); await w(2500); await pg.screenshot(path='/tmp/l2.jpg',type='jpeg',quality=80)
        await pg.click('#fm button'); await w(300); print('msg',await pg.evaluate("document.querySelector('#fs').textContent"),await pg.evaluate('document.activeElement.name'))
        await pg.set_viewport_size({'width':1000,'height':700}); await w(1200); await pg.screenshot(path='/tmp/l3.jpg',type='jpeg',quality=80); await pg.set_viewport_size({'width':1440,'height':700}); await w(1200); await pg.screenshot(path='/tmp/l4.jpg',type='jpeg',quality=80)
        await b.close()
asyncio.run(m())

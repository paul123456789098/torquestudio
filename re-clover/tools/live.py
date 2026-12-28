import asyncio,json,math
from playwright.async_api import async_playwright
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader']); c=await b.new_context(viewport={'width':1512,'height':827},device_scale_factor=1); pg=await c.new_page()
        pg.on('console',lambda m:print('C',m.type,m.text[:400]) if 'GPU stall' not in m.text and 'GL Driver' not in m.text else None); pg.on('pageerror',lambda e:print('ERR',str(e)[:900]))
        await pg.goto('http://localhost:8011/site/index.html?ds=.22&gw=256')
        await pg.wait_for_function("document.documentElement.classList.contains('gl')",timeout=120000); print('gl on')
        L=lambda:pg.evaluate('__live()'); w=pg.wait_for_timeout
        await w(9000); s=await L(); print('intro pose',[round(x) for x in s['ST']['p']['c']],'raf',s['raf'],'acc',s['acc'],'maps',len(s['maps']),'tx',len(s['tx']))
        # hover / drag the clover
        await pg.mouse.move(1160,360); await w(700); s=await L(); print('tilt',s['tilt'],'cursor',await pg.evaluate('document.documentElement.style.cursor'))
        await pg.mouse.down(); await pg.mouse.move(1230,380,steps=4); await pg.mouse.move(1330,430,steps=4); s=await L(); print('spin held',[round(x,2) for x in s['spin']]); await pg.mouse.up(); await w(600); s=await L(); print('after release',[round(x,2) for x in s['spin']]); await w(6000); s=await L(); print('settled',[round(x,3) for x in s['spin']])
        sel=await pg.evaluate('getSelection().toString().length'); print('selection',sel)
        # wheel
        for i in range(6): await pg.mouse.wheel(0,120); await w(60)
        await w(1500); print('scroll',await pg.evaluate('scrollY'),'hdr',(await L())['hs']); await pg.mouse.wheel(0,-60); await w(900); print('scroll up',await pg.evaluate('scrollY'),'hdr',(await L())['hs'])
        # nav anchor
        await pg.click('#hd nav a[href="#services"]'); await w(3500); print('services at',await pg.evaluate("document.querySelector('#services h2').getBoundingClientRect().top"),'y',await pg.evaluate('scrollY'))
        await pg.hover('#sl li:nth-child(4) button'); await w(1500); s=await L(); print('rod',s['rod'],s['act'],await pg.evaluate("document.querySelector('#sd h3').textContent"))
        await pg.mouse.move(1400,200); await w(1500); s=await L(); print('rod auto',s['rod'],s['act'])
        # industries lens drag
        y=await pg.evaluate("(()=>{const r=document.querySelector('[data-a=s1]').getBoundingClientRect();return r.top+scrollY+r.height/2})()"); await pg.evaluate(f'scrollTo(0,{y}-413)'); await w(2500); s=await L(); print('land',[round(x,2) for x in s['ST']['land']]); 
        q=await pg.evaluate("(()=>{const r=document.querySelector('[data-a=s1]').getBoundingClientRect();return [r.left+r.width/2-.34*r.width/2,r.top+r.height/2+.34*r.height/2]})()"); await pg.mouse.move(*q); await w(500); print('cursor lens',await pg.evaluate('document.documentElement.style.cursor')); await pg.mouse.down(); await pg.mouse.move(q[0]+120,q[1]-60,steps=6); await pg.mouse.up(); await w(1200); print('lens',(await L())['lens'][1])
        # team block
        y=await pg.evaluate("(()=>{const r=document.querySelector('[data-a=t0]').getBoundingClientRect();return r.top+scrollY+r.height/2})()"); await pg.evaluate(f'scrollTo(0,{y}-413)'); await w(2000); await pg.mouse.move(230,413); await w(400); print('cursor blk',await pg.evaluate('document.documentElement.style.cursor')); await pg.mouse.down(); await pg.mouse.move(330,430,steps=5); await pg.mouse.up(); await w(1200); print('blk',(await L())['blk'][0])
        # name
        await pg.evaluate("document.querySelector('#fm').scrollIntoView({block:'center'})"); await w(1500); await pg.click('[name=first]'); await pg.keyboard.type('Alex',delay=90); await w(3500); s=await L(); print('name',s['nm'],len(s['maps']))
        await pg.click('#fm button'); await w(300); print('msg',await pg.evaluate("document.querySelector('#fs').textContent"),await pg.evaluate('document.activeElement.name')); await pg.screenshot(path='/home/claude/w/shots/live1.jpg',type='jpeg',quality=80)
        # resize mid page
        await pg.set_viewport_size({'width':1280,'height':680}); await w(3000); await pg.screenshot(path='/home/claude/w/shots/live2.jpg',type='jpeg',quality=80); print('resized',await pg.evaluate('scrollY'),await pg.evaluate("document.querySelector('#gl').width"))
        s=await L(); print('idle raf',s['raf'],s['acc']); await w(8000); s=await L(); print('idle raf',s['raf'],s['acc']); await b.close()
asyncio.run(m())

# the finished file, opened from disk, used like a person would: python3 dev/qa.py file.html
import asyncio,sys,json
from playwright.async_api import async_playwright
F=sys.argv[1]; W,H=1512,827
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        pg=await b.new_page(viewport={'width':W,'height':H}); pg.set_default_timeout(120000); bad=[]; net=[]
        pg.on('pageerror',lambda e:bad.append('ERR '+str(e)[:600])); pg.on('console',lambda m:bad.append(m.type+' '+m.text[:400]) if m.type in('error','warning') and 'ReadPixels' not in m.text and 'parallel_shader' not in m.text else 0)
        pg.on('request',lambda r:net.append(r.url[:120]) if not r.url.startswith(('file:','data:','blob:')) else 0)
        await pg.goto('file://'+F+'#d=.3&k=1&q=.5'); await pg.wait_for_function('window.UMBRA&&UMBRA.frames>3',timeout=240000,polling=300)
        ev=pg.evaluate; y=lambda: ev('Math.round(scrollY)')
        async def settle(ms=900):
            last=None
            for _ in range(40):
                await pg.wait_for_timeout(ms//3); c=await y()
                if c==last: break
                last=c
        print('loaded', await ev('({t0:Math.round(UMBRA.t0),views:UMBRA.views.length,h:document.documentElement.scrollHeight,sw:document.documentElement.scrollWidth})'))
        # one tick of the wheel must move the scene
        p0=await ev('UMBRA.views[0].phi'); await pg.mouse.move(700,300); await pg.mouse.wheel(0,100); await settle(); print('one tick: scroll',await y(),'phase',p0,'->',await ev('UMBRA.views[0].phi'))
        # hand turns the shoe
        q0=await ev('UMBRA.views[0].turn.q.toArray()'); await ev('scrollTo(0,0)'); await settle(); await pg.mouse.move(760,300); await pg.mouse.down(); 
        for i in range(6): await pg.mouse.move(760+i*30,300+i*6); await pg.wait_for_timeout(120)
        q1=await ev('UMBRA.views[0].turn.q.toArray()'); await pg.mouse.up(); print('shoe turned', [round(v,2) for v in q1], 'grab released', await ev("!document.documentElement.classList.contains('grab')"))
        # letters give under the pointer
        await pg.mouse.move(420,600); await pg.wait_for_timeout(1500); print('dent under pointer', await ev('Math.max(...UMBRA.views[0].hh).toFixed(1)'))
        # menu
        for a in ['rubber','foam','carbon','mesh','release']:
            await ev('scrollTo(0,0)'); await settle(); await pg.click(f'nav a[href="#{"reserve" if a=="release" else a}"]'); await settle(1500); t=await ev(f"Math.round(document.querySelector('#{a}').getBoundingClientRect().top)"); print('menu',a,'top',t)
        await ev('scrollTo(0,0)'); await settle(); await pg.click('header .btn'); await settle(1500); print('reserve button -> release top', await ev("Math.round(document.querySelector('#release').getBoundingClientRect().top)"))
        # keys
        await ev('scrollTo(0,0)'); await settle(); await pg.keyboard.press('PageDown'); await settle(); a=await y(); await pg.keyboard.press('Space'); await settle(); c=await y(); await pg.keyboard.press('End'); await settle(1500); d=await y(); await pg.keyboard.press('Home'); await settle(1500); print('PageDown',a,'Space',c,'End',d,'Home',await y())
        # egg
        fy=await ev("document.querySelector('#egg').getBoundingClientRect().top+scrollY-420"); await ev(f'scrollTo(0,{fy})'); await settle(); await pg.click('#egg'); await pg.wait_for_timeout(700); print('eggs dropped', await ev("UMBRA.views.find(v=>v.live).live.length"))
        # plate
        cy=await ev("document.querySelector('#carbon').getBoundingClientRect().top+scrollY+120"); await ev(f'scrollTo(0,{cy})'); await settle(); r=await ev("(()=>{const v=UMBRA.views.find(v=>v.pull!==undefined),r=v.el.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2-v.z*100*v.k]})()"); await pg.mouse.move(r[0],r[1]); await pg.mouse.down(); 
        for i in range(6): await pg.mouse.move(r[0],r[1]+i*10); await pg.wait_for_timeout(250)
        print('plate pulled', await ev("UMBRA.views.find(v=>v.pull!==undefined).last")); await pg.mouse.up(); await pg.wait_for_timeout(5000); print('plate let go', await ev("UMBRA.views.find(v=>v.pull!==undefined).last"))
        # saw by hand
        sy=await ev("document.querySelector('#s-cut').getBoundingClientRect().top+scrollY+300"); await ev(f'scrollTo(0,{sy})'); await settle(); a=await ev("document.querySelector('.tot').textContent"); await pg.mouse.move(800,400); await pg.mouse.down()
        for i in range(6): await pg.mouse.move(800+i*30,400); await pg.wait_for_timeout(250)
        await pg.mouse.up(); await settle(); print('cut', a,'->', await ev("document.querySelector('.tot').textContent"),'sum of layers', await ev("[...document.querySelectorAll('.lay b')].reduce((s,b)=>s+ +b.textContent,0).toFixed(1)"))
        # the bow stays whole and changes sides when the blade passes the knot
        ky=await ev("document.querySelector('#s-cut').getBoundingClientRect().top+scrollY")
        for d in (700,760,700): await ev(f'scrollTo(0,{ky+d})'); await pg.wait_for_timeout(6000); print('bow at',d, await ev("(()=>{const v=UMBRA.views.find(v=>v.caps);return [v.x.toFixed(1),v.o,v.whole,v.C.position.x.toFixed(3),v.A.position.x.toFixed(3),v.B.position.x.toFixed(3)]})()"))
        # order form
        ry=await ev("document.querySelector('#release').getBoundingClientRect().top+scrollY+190"); await ev(f'scrollTo(0,{ry})'); await settle(); await pg.click('.sz button[value="40"]'); await pg.wait_for_timeout(1200); print('size 40', await ev("[document.querySelector('.wt').textContent,document.querySelector('.cv').textContent,document.querySelector('button[type=submit]').textContent,UMBRA.views.find(v=>v.choose).f.toFixed(3)]"))
        await pg.click('button[type=submit]'); print('empty email', await ev("[document.activeElement.id,document.querySelector('#em').placeholder]")); await pg.fill('#em','run@umbra.test'); await pg.click('button[type=submit]'); print('sent', await ev("[document.querySelector('button[type=submit]').textContent,document.querySelector('#em').placeholder]"))
        t0=await ev("document.querySelector('.label').style.transform.slice(0,40)"); bx=await ev("(()=>{const v=UMBRA.views.find(v=>v.choose),r=v.rect,b=v.hb;return [r.left+(b[0]+b[2])/2,r.top+b[1]+60]})()"); await pg.mouse.move(*bx); await pg.mouse.down()
        for i in range(5): await pg.mouse.move(bx[0]+i*25,bx[1]); await pg.wait_for_timeout(250)
        t1=await ev("document.querySelector('.label').style.transform.slice(0,40)"); yw=await ev("UMBRA.views.find(v=>v.choose).yw.toFixed(2)"); await pg.mouse.up(); await pg.wait_for_timeout(9000); print('stand turned',yw,t0!=t1,'back to',await ev("UMBRA.views.find(v=>v.choose).yw.toFixed(3)"))
        print('links', await ev("[...document.querySelectorAll('a')].map(a=>a.getAttribute('href')).join(' ')"))
        # resize in the middle
        await pg.set_viewport_size({'width':1280,'height':680}); await pg.wait_for_timeout(1500); await pg.set_viewport_size({'width':1512,'height':827}); await pg.wait_for_timeout(1500); print('after resize', await ev('({w:UMBRA.w,h:UMBRA.h,sw:document.documentElement.scrollWidth,cv:[document.querySelector("#gl").width,document.querySelector("#gl").height]})'))
        # fast down and back
        for d in (3000,3000,-2500,4000,-6000,5000): await pg.mouse.wheel(0,d); await pg.wait_for_timeout(200)
        await settle(1500); print('jerky scroll ended at', await y(),'steps',await ev('UMBRA.steps'))
        print('PROBLEMS',json.dumps(bad[:12],ensure_ascii=False)); print('REQUESTS OUT',net[:10]); await b.close()
asyncio.run(main())

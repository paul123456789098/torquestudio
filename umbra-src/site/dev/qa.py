# the finished file, opened from disk and used like a visitor would: python3 dev/qa.py file.html [w h]
import asyncio,sys,json
from playwright.async_api import async_playwright
F=sys.argv[1]; W,H=(int(sys.argv[2]),int(sys.argv[3])) if len(sys.argv)>3 else (1512,827)
async def main():
    async with async_playwright() as P:
        b=await P.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=await b.new_page(viewport={'width':W,'height':H}); err=[]; req=[]
        pg.on('console',lambda m: err.append(m.type+' '+m.text[:300]) if m.type in('error','warning') and 'GPU stall' not in m.text and 'GL Driver' not in m.text else None); pg.on('pageerror',lambda e: err.append('ERR '+str(e)[:600])); pg.on('request',lambda r: req.append(r.url[:120]) if not r.url.startswith(('file:','data:','blob:')) else None)
        ev=pg.evaluate; await pg.goto('file://'+F); await pg.wait_for_function('window.UMBRA&&UMBRA.first',timeout=60000); print('first picture ms',round(await ev('UMBRA.first'))); await pg.wait_for_function('UMBRA.ready',timeout=90000); print('all reels ms',round(await ev('performance.now()')))
        S=lambda: ev("({y:Math.round(scrollY),L:(UMBRA.o.L||[]).map(l=>[l.n,+l.f.toFixed(2),l.ok]),F:UMBRA.o.F,k:UMBRA.o.k&&+UMBRA.o.k.toFixed(1),say:[...document.querySelectorAll('.t.on')].map(e=>e.innerText.replace(/\\s+/g,' ').slice(0,46)),num:document.querySelector('#num').classList.contains('on')?document.querySelector('#num').innerText.replace(/\\s+/g,' '):'',fr:UMBRA.frames})")
        go=lambda s,off=0: ev(f"(()=>{{const e=document.querySelector('{s}');UMBRA.lenis.scrollTo(e.getBoundingClientRect().top+scrollY+{off}*innerHeight,{{immediate:true}})}})()")
        await pg.wait_for_timeout(5000); a=await S(); print('intro done',a); await pg.mouse.move(W*.5,H*.5); await pg.mouse.wheel(0,100); await pg.wait_for_timeout(1800); c=await S(); print('one notch',c); assert c['L'][0][1]!=a['L'][0][1]
        for i in range(8): await pg.mouse.wheel(0,120); await pg.wait_for_timeout(60)
        await pg.wait_for_timeout(1500); print('eight more',await S())
        for i in range(4): await pg.mouse.wheel(0,-300); await pg.wait_for_timeout(50)
        await pg.wait_for_timeout(1500); print('back up',await S())
        for h in ('rubber','foam','carbon','flight','mesh','release'):
            await go('#top'); await pg.wait_for_timeout(300); await pg.click(f'header a[href="#{h}"]'); await pg.wait_for_timeout(5200); s=await S(); print('menu',h,s['y'],s['L'],s['say'],s['num'],await ev(f"Math.round(document.querySelector('#{h}').getBoundingClientRect().top)"))
        await go('#s-c',1.6); await pg.wait_for_timeout(1500); x0=await ev('UMBRA.st.x'); await pg.mouse.move(W*.7,H*.6); await pg.mouse.down(); await pg.wait_for_timeout(1200); x1=await ev('UMBRA.st.x'); n1=(await S())['num']; await pg.mouse.up(); await pg.wait_for_timeout(2500); print('foam rest, pressed, let go',round(x0*11.5,2),round(x1*11.5,2),round(await ev('UMBRA.st.x')*11.5,2),'number while pressed',n1)
        await go('#s-e',1.4); await pg.wait_for_timeout(1500); f0=(await S())['L'][0][1]; await pg.mouse.move(W*.6,H*.5); await pg.mouse.down()
        for k in range(12): await pg.mouse.move(W*.6-k*22,H*.5); await pg.wait_for_timeout(30)
        await pg.mouse.up(); await pg.wait_for_timeout(1500); s=await S(); print('turned by hand',f0,s['L'][0][1],s['say'],s['num'])
        g=[]
        for k in range(9): await go('#s-e',.84+k*1.78/9); await pg.wait_for_timeout(420); g.append((await S())['num'])
        print('parts add up',g)
        for off in (.02,.5,1.2,1.9,2.4): await go('#s-f',off); await pg.wait_for_timeout(900); s=await S(); print('strobe',off,s['say'],s['num'])
        await go('#s-g',.1); await pg.wait_for_timeout(2500); bt=await pg.query_selector_all('.boxes button'); print('boxes',len(bt)); await bt[2].click(); await pg.wait_for_timeout(900); print('size 40',await ev("[document.querySelector('.eu').textContent,document.querySelector('.cv').textContent,document.querySelector('.wt').textContent,UMBRA.st.lampG.map(v=>+v.toFixed(2)).join(' ')]")); await pg.fill('#em','a@b'); await pg.click('form button[type=submit]'); print('bad mail:',await ev("document.querySelector('.ok').textContent")); await pg.fill('#em','me@run.es'); await pg.click('form button[type=submit]'); print('good mail:',await ev("document.querySelector('.ok').textContent"))
        await ev("UMBRA.lenis.scrollTo(document.documentElement.scrollHeight,{immediate:true})"); await pg.wait_for_timeout(1800); print('end',await S(),await ev("[...document.querySelectorAll('.tq a')].map(a=>{const r=a.getBoundingClientRect();return [a.getAttribute('href'),Math.round(r.top),Math.round(r.bottom)]})")); hit=await ev("(()=>{const r=document.querySelector('.tq a').getBoundingClientRect(),e=document.elementFromPoint(r.left+r.width/2,r.top+r.height/2);return e&&e.className})()"); print('the last button can be clicked:',hit)
        await go('#top'); await pg.wait_for_timeout(800); print('first button can be clicked:',await ev("(()=>{const r=document.querySelector('header .btn').getBoundingClientRect(),e=document.elementFromPoint(r.left+r.width/2,r.top+r.height/2);return e&&e.className})()")); await pg.click('#play'); await pg.wait_for_timeout(2500); y=await ev('scrollY'); await pg.mouse.wheel(0,50); await pg.wait_for_timeout(600); y2=await ev('scrollY'); await pg.wait_for_timeout(700); print('plays by itself',round(y),'stops on the wheel',round(y2),round(await ev('scrollY')),await ev('UMBRA.st.play'))
        await pg.wait_for_timeout(11000); n=await ev('UMBRA.frames'); await pg.wait_for_timeout(1500); print('pictures drawn at rest',await ev('UMBRA.frames')-n,await ev('UMBRA.why'))
        await pg.set_viewport_size({'width':1180,'height':700}); await pg.wait_for_timeout(900); print('resized',await ev("[UMBRA.film.w,UMBRA.film.h,document.documentElement.scrollWidth]")); await ev("(async()=>{for(let i=0;i<60;i++){UMBRA.lenis.scrollTo(Math.random()*(document.documentElement.scrollHeight-innerHeight),{immediate:true});await new Promise(r=>setTimeout(r,60))}})()"); await pg.wait_for_timeout(2500); print('after wild jumps',await S())
        print('errors',err[:8]); print('outside requests',req[:5]); await b.close()
asyncio.run(main())

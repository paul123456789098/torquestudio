# real clicks on everything that looks like a button; the pointer is then held still and nothing may flicker under it
import asyncio,sys,os
from playwright.async_api import async_playwright
f=sys.argv[1]; W=int(os.environ.get('W',760)); H=int(os.environ.get('H',416))
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--allow-file-access-from-files','--disable-background-networking'])
        pg=await b.new_page(viewport={'width':W,'height':H}); errs=[]
        pg.on('console',lambda m: errs.append(m.text[:300]) if m.type=='error' else None); pg.on('pageerror',lambda e: errs.append('PE '+str(e)[:500]))
        await pg.goto('file://'+os.path.abspath(f)); await pg.wait_for_function('window.__ready===1',timeout=120000); await pg.wait_for_function('window.__warm===1',timeout=120000)
        st=lambda: pg.evaluate('[Math.round(scrollY/__M.k),document.documentElement.scrollHeight/__M.k|0]')
        async def rest(ms=1200): await pg.wait_for_timeout(ms)
        async def to(y): await pg.evaluate(f'window.scrollTo(0,{y}*__M.k)'); await rest(2500)
        async def still(sel):
            bx=await pg.locator(sel).first.bounding_box(); x,y=bx['x']+bx['width']/2,bx['y']+bx['height']/2; await pg.mouse.move(x,y); await pg.wait_for_timeout(500)
            r=await pg.evaluate('''async([x,y])=>{const s=new Set();for(let i=0;i<24;i++){await new Promise(r=>requestAnimationFrame(r));const e=document.elementFromPoint(x,y);s.add((e.id||e.className||e.tagName)+' '+getComputedStyle(e).backgroundColor+' '+getComputedStyle(e).cursor)}return[...s]}''',[x,y]); print('  hold',sel,r)
        await rest(); await still('.hero__cta .btn'); await still('.hero__cta .btn--g'); await still('.nav a')
        await pg.click('.nav a[href="#network"]'); await rest(5000); print('product ->',await st(), await pg.evaluate('Math.round(__sec.plat.top)'))
        for s in ('#approve','#explain'): await still(s)
        await pg.click('#approve'); await rest(1500); print('approve ->',await pg.evaluate('[ui.dataset.state,cap30.textContent,document.activeElement.id]')); await still('#undo'); await pg.screenshot(path='shots/c0.jpg',type='jpeg',quality=88)
        await pg.click('#undo'); await rest(); print('undo ->',await pg.evaluate('[ui.dataset.state,cap30.textContent]')); await pg.click('#explain'); await rest(500); print('explain ->',await pg.evaluate('[why.hidden,lines.hidden,explain.textContent]')); await pg.screenshot(path='shots/c1.jpg',type='jpeg',quality=88); await pg.click('#explain')
        t=await pg.evaluate('__sec.steer.top'); await to(t+40); await still('[data-side="-1"]'); await pg.click('[data-side="-1"]'); await rest(2500); print('pay early ->',await pg.evaluate('[floor.textContent,sSave.textContent]')); await pg.screenshot(path='shots/c2.jpg',type='jpeg',quality=88); await pg.click('[data-side="1"]'); await rest(2500); print('hold ->',await pg.evaluate('[floor.textContent,sSave.textContent]')); await pg.screenshot(path='shots/c3.jpg',type='jpeg',quality=88); await pg.click('[data-side="1"]')
        t=await pg.evaluate('__sec.integ.top'); await to(t+60); await still('#cats button'); 
        for i in range(7): await pg.locator('#cats button').nth(i).click(); await rest(700)
        await pg.screenshot(path='shots/c4.jpg',type='jpeg',quality=88); await pg.locator('#cats button').nth(6).click()
        t=await pg.evaluate('__sec.faq.top'); await to(t)
        for i in (1,2,3,4,0):
            await pg.locator('.q button').nth(i).click(); await rest(1600); print('q',i,await pg.evaluate("[[...document.querySelectorAll('.q')].map(q=>+q.classList.contains('on')).join(''),Math.round(__sec.final.top)]"),await st())
            if i in (1,4): await pg.screenshot(path=f'shots/c{5 if i==1 else 6}.jpg',type='jpeg',quality=88)
        await still('.q button'); await pg.keyboard.press('End'); await rest(5000); print('end ->',await st(),await pg.evaluate('[Math.round(__coin.x),Math.round(__coin.y),__coin.own]')); await still('.final__cta'); await pg.screenshot(path='shots/c7.jpg',type='jpeg',quality=88)
        await pg.click('.foot__logo'); await rest(2500); print('home ->',await st()); print('errs',errs); await b.close()
asyncio.run(main())

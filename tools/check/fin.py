# fin.py desk|phone : the finished file from disk, used like a person would. nothing may ask the network, nothing may complain
import os; ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); TMP=os.environ.get('OUT',ROOT+'/out'); os.makedirs(TMP,exist_ok=True)
import asyncio, sys, json
from playwright.async_api import async_playwright
async def main(kind):
    ph=kind=='phone'
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); c=await b.new_context(viewport=dict(width=390,height=844) if ph else dict(width=1008,height=551),device_scale_factor=.5 if not ph else 1,is_mobile=ph,has_touch=ph); g=await c.new_page(); g.set_default_timeout(600000); out=set(); msg=[]
        g.on('request',lambda r: out.add(r.url[:120]) if not r.url.startswith(('file:','data:','blob:')) else None); g.on('pageerror',lambda e: msg.append('E '+str(e)[:400])); g.on('console',lambda m: msg.append(m.type+' '+m.text[:200]) if m.type in('error','warning') and 'GPU stall' not in m.text else None)
        await g.goto('file://'+ROOT+'/web/dist/LuckyStreak.html'); await g.evaluate('app.boot'); print('marks',await g.evaluate('app.marks')); await g.wait_for_function('!app.todo'); 
        st=lambda: g.evaluate('({y:+(scrollY/app.L.vh).toFixed(2),z:app.pins.zone,h:document.querySelector("header").className,q:app.q,over:document.documentElement.scrollWidth-innerWidth})')
        if not ph:
            await g.mouse.move(500,300)
            for n,(k,dy,t) in dict(slow=(14,60,60),fast=(10,1400,16),jerk=(12,900,16),back=(8,-1500,16)).items():
                for i in range(k): await g.mouse.wheel(0,dy if n!='jerk' else (dy if i%2 else -dy*.6)); await g.wait_for_timeout(t)
                await g.wait_for_timeout(1500); print(n,await st())
            for h in ('#live','#week','#partners','#faq','#contact'):
                ok=await g.evaluate('h=>{const a=document.querySelector(`header a[href="${h}"]`);if(a)a.click();return !!a}',h); await g.wait_for_timeout(9000); r=await g.evaluate('h=>document.querySelector(h).getBoundingClientRect().top/app.L.vh',h); print('link',h,ok,round(r,2),await st())
        else:
            for y in (3,8,12.5,17,21,6,0): await g.evaluate('y=>scrollTo(0,y*app.L.vh)',y); await g.wait_for_timeout(1500); print(y,await st())
        await g.evaluate('scrollTo(0,document.documentElement.scrollHeight*.45)'); await g.wait_for_timeout(1500); a=await st(); await g.set_viewport_size(dict(width=430,height=900) if ph else dict(width=900,height=600)); await g.wait_for_timeout(5000); print('resized',a,await st())
        print('outside requests',out,'messages',msg); await b.close()
asyncio.run(main(sys.argv[1]))

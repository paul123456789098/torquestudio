# still.py out W H dpr "js moment" ...: exact moments of the film, without scrolling
import asyncio,sys,json; from playwright.async_api import async_playwright
async def main():
    out,W,H,dpr=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]); qs=sys.argv[5:]
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); c=await b.new_context(viewport=dict(width=W,height=H),device_scale_factor=dpr); g=await c.new_page(); g.on('console',lambda m:(m.type in('error','warning') and 'GPU stall' not in m.text and '404' not in m.text) and print('·',m.text[:600])); g.on('pageerror',lambda e:print('ERR',str(e)[:900])); await g.goto('http://127.0.0.1:8140/dev/index.html'); await g.wait_for_function("window.FILMDBG&&document.documentElement.classList.contains('on')",timeout=60000)
        for i,q in enumerate(qs):
            await g.evaluate('q=>{ window.__F=(0,eval)("("+q+")"); FILMDBG.wake(4); }',q); 
            for _ in range(60):
                await g.wait_for_timeout(250); ok=await g.evaluate("()=>{ const F=window.FILMDBG,m=window.__F,r=F.R[m.shot],i=Math.floor(r.at(m.t)),st=F.SETS.S[m.shot],live=st&&Math.abs(m.t-st.i)<1.02; FILMDBG.wake(3); return (!live||(F.SETS.on[m.shot]&&F.SETS.on[m.shot].ok))&&!!(r.tex(i)&&(r.n===1||(r.tex(Math.min(i+1,r.n-1))&&r.F.get(Math.min(i,r.n-2))))); }")
                if ok: break
            await g.wait_for_timeout(900); f=out.replace('.jpg',f'_{i}.jpg'); await g.screenshot(path=f,type='jpeg',quality=94)
        await b.close()
asyncio.run(main())

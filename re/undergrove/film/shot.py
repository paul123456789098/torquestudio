# shot.py out W H scroll[,scroll..] [wait] [dpr]: pictures of the dev page at given scroll positions (px, or beat names with +vh)
import asyncio,sys; from playwright.async_api import async_playwright
async def main():
    out,W,H,pos=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4].split(','); wait=float(sys.argv[5]) if len(sys.argv)>5 else 1.5; dpr=float(sys.argv[6]) if len(sys.argv)>6 else 1; url=sys.argv[7] if len(sys.argv)>7 else 'http://127.0.0.1:8140/dev/index.html'
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); c=await b.new_context(viewport=dict(width=W,height=H),device_scale_factor=dpr); g=await c.new_page(); g.on('console',lambda m:print('·',m.text[:400])); g.on('pageerror',lambda e:print('ERR',str(e)[:900])); await g.goto(url); await g.wait_for_function("window.FILMDBG&&document.documentElement.classList.contains('on')",timeout=60000)
        for i,q in enumerate(pos):
            y=await g.evaluate("q=>{ const F=window.FILMDBG,m=q.match(/^([a-zA-Z]+)(?:\\+([-\\d.]+))?$/); const y=m?F.B[m[1]]+(+m[2]||0)*innerHeight:+q; window.scrollTo(0,y); return y; }",q); await g.wait_for_timeout(int(wait*1000)); f=out if len(pos)==1 else out.replace('.jpg',f'_{i}.jpg'); await g.screenshot(path=f,type='jpeg',quality=92); print(q,round(y),await g.evaluate("(()=>{ const F=window.FILMDBG,m=F.moment(scrollY); return [m.shot,+m.t.toFixed(2),m.b,m.tb&&+m.tb.toFixed(2),+m.mix.toFixed(2),+m.ex.toFixed(2)].join(' '); })()"))
        await b.close()
asyncio.run(main())

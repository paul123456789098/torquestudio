# look at the flight between two real pictures: python3 dev/orbit.py out f1 f2 ... [name=T] [up=0]
import asyncio,sys
from playwright.async_api import async_playwright
a=[x for x in sys.argv[2:] if '=' not in x]; o=dict(x.split('=') for x in sys.argv[2:] if '=' in x)
async def main():
    async with async_playwright() as P:
        b=await P.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=await b.new_page(viewport={'width':1512,'height':827},device_scale_factor=1); logs=[]
        pg.on('console',lambda m:logs.append(m.type+' '+m.text[:900])); pg.on('pageerror',lambda e:logs.append('ERR '+str(e)[:1500])); await pg.goto('http://127.0.0.1:8802/site/dev/index.html?shot=1&d=1&peak=28'); await pg.wait_for_function('window.READY',timeout=120000,polling=200)
        await pg.evaluate("async n=>{ document.querySelectorAll('main,#air,header,#tqb,#clock').forEach(e=>e.style.visibility='hidden'); const b=new Uint8Array(await (await fetch('/out/film/'+n+'.reel')).arrayBuffer()); const r=window.Q=new (APP.R.A.constructor)(APP.film.g,n,b); r.h.N=45; await r.open(); }",o.get('name','T'))
        for f in a:
            t=await pg.evaluate("async([f,up,sp])=>{ const r=window.Q,F=APP.film; for(let i=0;i<200;i++){ r.need(f,1,1,true); if(r.ring(f)[2]) break; await new Promise(q=>setTimeout(q,60)); } const t=performance.now(); const ok=F.orbit(r,f-sp,f,'t',up); const d=F.develop(F.T.t,1,'d'); const c=F.cover(r.h.w,r.h.h); F.show({L0:d,V0:[c[0],c[1],.5,.5],seed:3,grain:.03,vig:.16}); return [ok,r.ring(f),performance.now()-t]; }",[float(f),float(o.get('up',0)),float(o.get('span',0))]); print(f,t); await pg.screenshot(path=f'{sys.argv[1]}_{f}.jpg',type='jpeg',quality=92)
        for l in logs[:12]:
            if 'ReadPixels' not in l and 'GL Driver' not in l: print('LOG',l)
        await b.close()
asyncio.run(main())

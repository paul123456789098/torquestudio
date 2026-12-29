# let the page stand still at a place until time has come to rest there: python3 dev/rest.py out.jpg a0 [d=2] [w=1512 h=827]
import asyncio,sys,time
from playwright.async_api import async_playwright
o=dict(x.split('=') for x in sys.argv[3:]); W,H=int(o.get('w',1512)),int(o.get('h',827)); k=sys.argv[2]
async def main():
    async with async_playwright() as P:
        b=await P.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=await b.new_page(viewport={'width':W,'height':H},device_scale_factor=float(o.get('d',2))); pg.on('pageerror',lambda e:print('ERR',str(e)[:900])); await pg.goto(f"http://127.0.0.1:8802/site/dev/index.html?shot=1&d={o.get('d','2')}&peak=28"); await pg.wait_for_function('window.READY',timeout=120000,polling=200); t=time.time()
        r=await pg.evaluate("async([k,off])=>{ const e=document.querySelector('#s-'+k); const y=Math.max(0,e.getBoundingClientRect().top+scrollY+off*innerHeight); scrollTo(0,y); APP.dbg.y=y; Object.assign(APP.st,{intro:1}); let n=0; for(;n<220;n++){ const go=APP.step(.05); await new Promise(r=>setTimeout(r,2)); if(!go&&n>20) break; } return [n,(APP.o.L||[]).map(l=>[l.n,+l.f.toFixed(3),l.ok]),APP.st.focus,APP.why]; }",[k[0],float(k[1:] or 0)]); print(r,round(time.time()-t,1),'s'); await pg.screenshot(path=sys.argv[1],type='jpeg',quality=93); await b.close()
asyncio.run(main())

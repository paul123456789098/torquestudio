# look at places on the page: python3 dev/see.py out_prefix a0 a0.6 a1.4 b0.3 ... [--w 1512 --h 827 --d 1 --q "peak=2" --url ... --pin '{"hold":true}']
import asyncio,sys,argparse,json
from playwright.async_api import async_playwright
p=argparse.ArgumentParser(); p.add_argument('pre'); p.add_argument('at',nargs='*'); p.add_argument('--w',type=int,default=1512); p.add_argument('--h',type=int,default=827); p.add_argument('--d',type=float,default=1); p.add_argument('--q',default='peak=2'); p.add_argument('--url',default=''); p.add_argument('--pin',default='{}'); p.add_argument('--n',type=int,default=50); p.add_argument('--sheet',type=int,default=0); a=p.parse_args()
async def main():
    async with async_playwright() as P:
        b=await P.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=await b.new_page(viewport={'width':a.w,'height':a.h},device_scale_factor=a.d); logs=[]
        pg.on('console',lambda m:logs.append(m.type+' '+m.text[:900])); pg.on('pageerror',lambda e:logs.append('ERR '+str(e)[:1500])); await pg.goto(a.url or f'http://127.0.0.1:8802/site/dev/index.html?shot=1&d={a.d}&{a.q}')
        try: await pg.wait_for_function('window.READY',timeout=120000,polling=200)
        except Exception as e: logs.append('TIMEOUT')
        out=[]
        for k in a.at:
            r=await pg.evaluate("async([k,off,pin,n])=>{ const e=document.querySelector('#s-'+k); const y=Math.max(0,e.getBoundingClientRect().top+scrollY+off*innerHeight); window.scrollTo(0,y); await new Promise(r=>setTimeout(r,30)); return [Math.round(scrollY),await APP.at(scrollY,{pin,n})] }",[k[0],float(k[1:] or 0),json.loads(a.pin),a.n]); f=f'{a.pre}_{k}.jpg'; await pg.screenshot(path=f,type='jpeg',quality=90); out.append(f); print(k,r,flush=True)
        for l in logs[:12]:
            if 'ReadPixels' not in l and 'GL Driver' not in l: print('LOG',l)
        await b.close()
        if a.sheet:
            import cv2,numpy as np; I=[cv2.imread(f) for f in out]; h,w=I[0].shape[:2]; s=min(1,1900/(w*a.sheet)); I=[cv2.resize(i,(int(w*s),int(h*s)),interpolation=cv2.INTER_AREA) for i in I]
            while len(I)%a.sheet: I.append(I[0]*0)
            cv2.imwrite(a.pre+'_sheet.jpg',np.vstack([np.hstack(I[k:k+a.sheet]) for k in range(0,len(I),a.sheet)]),[1,90])
asyncio.run(main())

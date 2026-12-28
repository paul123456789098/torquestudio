# sheet.py out.jpg cols "query" sec:p[:dy] ... : several moments of the page on one sheet (one browser, one page load per moment)
import asyncio,sys,io
from playwright.async_api import async_playwright
from PIL import Image
async def main():
    out,cols,q=sys.argv[1],int(sys.argv[2]),sys.argv[3]; sh=sys.argv[4:]; W,H=1512,827
    if '@' in out: out,s=out.split('@'); W,H=map(int,s.split('x'))
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--disable-background-networking','--no-first-run',f'--window-size={W},{H+200}'])
        c=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=1); pg=await c.new_page(); er=[]
        pg.on('console',lambda m: er.append(m.text[:400]) if m.type=='error' and '404' not in m.text and 'ERR_' not in m.text else None); pg.on('pageerror',lambda e: er.append(str(e)[:400])); T=[]
        await pg.goto(f'http://localhost:8123/t_app.html?shot=1&dpr=1&live=1&{q}')
        for _ in range(400):
            t=await pg.title()
            if t.startswith('ready') or t.startswith('ERR'): break
            await asyncio.sleep(.5)
        for s in sh:
            a=s.split(':'); await pg.evaluate('([s,p,d])=>window.__sp.shoot(s,p,d)',[a[0],float(a[1]) if len(a)>1 else 0,float(a[2]) if len(a)>2 else 0]); T.append(Image.open(io.BytesIO(await pg.screenshot(type='jpeg',quality=90))))
        await b.close()
    k=min(1,1290/W) if cols>1 else 1; T=[t.resize((int(W*k),int(H*k)),Image.LANCZOS) for t in T]; w,h=T[0].size; n=len(T); S=Image.new('RGB',(cols*w+(cols-1)*8,((n+cols-1)//cols)*(h+8)-8),'#f0f')
    for i,t in enumerate(T): S.paste(t,((i%cols)*(w+8),(i//cols)*(h+8)))
    S.save(out,quality=88); print(out,S.size,*er[:6])
asyncio.run(main())

# a state may end in @x,y: where the hand is, 0..1
# shot.py outprefix WxH[@dpr] state state ... : a state is id:p[:e] (section and place inside it), s=12.3 (scroll in screens) or i=1.4 (seconds of the opening)
import asyncio,sys,json,time
from playwright.async_api import async_playwright
async def main():
    out,size=sys.argv[1:3]; d=1.
    if '@' in size: size,d=size.split('@'); d=float(d)
    w,h=map(int,size.split('x')); Q='still=1&dpr=%g'%d
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--no-first-run'])
        c=await b.new_context(viewport={'width':w,'height':h},device_scale_factor=d); pg=await c.new_page(); E=[]
        pg.on('console',lambda m: None if 'GPU stall' in m.text or 'GL Driver' in m.text else print('C',m.type,m.text[:1400])); pg.on('pageerror',lambda e: print('E',str(e)[:900]))
        t0=time.time(); await pg.goto('http://localhost:8123/film/t_app.html?'+Q); 
        for _ in range(400):
            if await pg.evaluate('!!window.__all'): break
            await asyncio.sleep(.4)
        print('loaded',round(time.time()-t0,1),'s')
        for i,s in enumerate(sys.argv[3:]):
            js='''async ({s})=>{ const f=window.__f; let S,intro=9; const M=f.c.mouse; M.in=false; if(s.includes('@')){ const [q,m]=s.split('@'),[x,y]=m.split(',').map(Number); s=q; M.in=true; M.x=x; M.y=y } if(s.startsWith('s=')) S=+s.slice(2); else if(s.startsWith('i=')){ S=0; intro=+s.slice(2) } else { const [id,p]=s.split(':'); S=f.at(f.S.find(k=>k.s.id===id),+p) } f.set(S); f.c.nd=1; f.S.forEach(k=>{k.rd=1}); f.c.intro=intro-.6; const n0=f.c.t; for(let i=0;i<60;i++) f.step(.04,1e6); f.c.intro=intro; const t=performance.now(); f.c.nd=0; for(let i=0;i<10;i++) if(f.S[1].s.build) f.S[1].s.build(); f.step(.016,1e6); const px=new Uint8Array(4); const gl=document.getElementById('gl').getContext('webgl2'); gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px); return Math.round(performance.now()-t)+'ms sc='+f.sc.toFixed(2)+' err='+gl.getError() }'''
            r=await pg.evaluate(js,{'s':s}); f=f'{out}{i:03d}.jpg'; await pg.screenshot(path=f,type='jpeg',quality=92); print(s,r,f)
        await b.close()
asyncio.run(main())

# dbg.py out.jpg "query" x y w h zoom js1 [js2 ...]: one load, several states, crops side by side
import sys,io
from playwright.sync_api import sync_playwright
from PIL import Image
out,q,x,y,w,h,z=sys.argv[1],sys.argv[2],*map(float,sys.argv[3:8]); js=sys.argv[8:]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    d=2 if 'dpr=2' in q else 1; c=b.new_context(viewport={'width':1512,'height':827},device_scale_factor=d); pg=c.new_page(); pg.set_default_timeout(180000)
    pg.on('console',lambda m: print('C',m.text[:300]) if m.type=='error' and '404' not in m.text and 'ERR_' not in m.text else None); pg.on('pageerror',lambda e: print('E',e))
    pg.goto('http://localhost:8123/t_app.html?shot=1&'+q); pg.wait_for_function("()=>/^(ready|ERR)/.test(document.title)"); T=[]
    for j in js:
        r=pg.evaluate(j); 
        if r is not None: print(r)
        im=Image.open(io.BytesIO(pg.screenshot(type='jpeg',quality=92))); T.append(im.crop([int(v*d) for v in (x,y,x+w,y+h)]).resize((int(w*z),int(h*z)),Image.LANCZOS))
    b.close(); S=Image.new('RGB',(sum(t.width+6 for t in T),T[0].height),(255,0,255)); o=0
    for t in T: S.paste(t,(o,0)); o+=t.width+6
    S.save(out,quality=92); print(S.size)

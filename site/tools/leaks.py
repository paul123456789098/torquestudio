# paints the sky magenta and looks for slivers of it where there should be none
import asyncio,cv2,numpy as np
from playwright.async_api import async_playwright
O='/home/claude/og/out/'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(channel='chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=await b.new_page(viewport={'width':1512,'height':827}); await pg.goto('http://127.0.0.1:8102/index.html?dev&rest=0&freeze&sh=64&nl=4')
        for _ in range(900):
            if 'full' in await pg.evaluate('document.documentElement.className'): break
            await pg.wait_for_timeout(200)
        await pg.evaluate("(()=>{ OG.E.P.sky=new OG.Prog(OG.SH.COPY_FS?'out vec2 uv;void main(){vec2 p=vec2((gl_VertexID<<1)&2,gl_VertexID&2);uv=p;gl_Position=vec4(p*2.-1.,1.,1.);}':'','in vec2 uv; out vec4 o; void main(){ o=vec4(60.,0.,60.,1.); }'); OG.E.post_=OG.E.post; document.querySelector('main').style.visibility='hidden'; document.querySelector('.head').style.visibility='hidden'; document.querySelectorAll('main *').forEach(e=>e.style.visibility='hidden'); })()")
        found=[]
        for x in np.arange(0,23.0,.1):
            await pg.evaluate(f"(()=>{{ const S=OG.S; const st=OG.state({x:.3f},[0,0],S); OG.render(st); }})()"); d=await pg.evaluate("document.querySelector('#gl').toDataURL('image/jpeg',.95)"); import base64; a=cv2.imdecode(np.frombuffer(base64.b64decode(d.split(',')[1]),np.uint8),1).astype(int)
            m=((a[...,2]>a[...,1]+70)&(a[...,0]>a[...,1]+70)).astype(np.uint8); n,l,s,c=cv2.connectedComponentsWithStats(m,connectivity=8)
            for i in range(1,n):
                x0,y0,w,h,ar=s[i]; 
                if ar>=6 and (ar<220 or ar/(max(w,h)+1e-6)<3.2): found.append((round(float(x),2),x0,y0,w,h,ar)); 
        seen={}
        for f in found: seen.setdefault(f[0],[]).append(f[1:])
        for k,v in seen.items(): print(k,len(v),[tuple(int(q) for q in t) for t in sorted(v,key=lambda t:-t[4])[:4]])
        await b.close()
asyncio.run(main())

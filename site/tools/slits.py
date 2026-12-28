# everything solid is drawn white, foliage grey, sky and holes black: thin black slivers are cracks between parts
import asyncio,cv2,numpy as np,sys,base64,os
from playwright.async_api import async_playwright
O='/home/claude/og/out/'; a0,a1,st=[float(v) for v in sys.argv[1].split(',')]; D=float(os.environ.get('DPR','2'))
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(channel='chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=await b.new_page(viewport={'width':1512,'height':827},device_scale_factor=D); pg.on('console',lambda m:print('LOG',m.text[:400]) if m.type=='error' and '404' not in m.text else None); await pg.goto('http://127.0.0.1:8102/index.html?dev&rest=0&freeze&sh=64&nl=4')
        for _ in range(900):
            if 'full' in await pg.evaluate('document.documentElement.className'): break
            await pg.wait_for_timeout(200)
        await pg.evaluate("""(()=>{ const S=OG.SH,E=OG.E,P=OG.Prog; const D={NL:4,TWOSH:1};
          const end=s=>{ const i=s.lastIndexOf('}'); return s.slice(0,i)+' o=vec4(vec3(FLAG),1.); }'; };
          const F=(vs,fs,d,v)=>new P(vs,end(fs).replace('FLAG',v),d);
          E.P.arch=F(S.ARCH_VS,S.ARCH_FS,{...D,LM:1,PAINT:1},'8.'); E.P.prop=F(S.ARCH_VS,S.ARCH_FS,{...D,PROBE:1},'8.'); E.P.model=F(S.ARCH_VS,S.ARCH_FS,{...D,LM:1,MODEL:1},'8.'); E.P.aged=F(S.ARCH_VS,S.ARCH_FS,{...D,LM:1,PAINT:1,AGE:1},'8.'); E.P.hole=F(S.ARCH_VS,S.ARCH_FS,{...D,LM:1,HOLE:1},'8.');
          E.P.trunk=F(S.TRUNK_VS,S.TRUNK_FS,D,'.12'); E.P.leaf=F(S.LEAF_VS,S.LEAF_FS,D,'.12'); E.P.slab=new P('out vec2 uv;void main(){vec2 p=vec2((gl_VertexID<<1)&2,gl_VertexID&2);uv=p;gl_Position=vec4(p*2.-1.,0.,1.);}','in vec2 uv; out vec4 o; void main(){ o=vec4(8.); }',{});
          E.drawSky=()=>{}; const post=E.post.bind(E); E.post=(s,c)=>post(s,{...c,bloom:0,ev:0}); })()""")
        k=np.ones((5,5),np.uint8); tot=0; pics=[]
        for x in np.arange(a0,a1+1e-6,st):
            await pg.evaluate(f"(()=>{{ const S=OG.S; const st=OG.state({x:.3f},[0,0],S); OG.render(st); }})()"); d=await pg.evaluate("document.querySelector('#gl').toDataURL('image/png')"); a=cv2.imdecode(np.frombuffer(base64.b64decode(d.split(',')[1]),np.uint8),0)
            sky=(a<60).astype(np.uint8); fol=((a>=60)&(a<190)).astype(np.uint8); big=cv2.dilate(cv2.morphologyEx(sky,cv2.MORPH_OPEN,k),np.ones((9,9),np.uint8)); thin=sky&(1-big)&(1-cv2.dilate(fol,np.ones((25,25),np.uint8)))
            n,l,s,c=cv2.connectedComponentsWithStats(thin,connectivity=8); L=[tuple(int(v) for v in s[i]) for i in range(1,n) if s[i][4]>=3]; tot+=len(L)
            if L: L.sort(key=lambda t:-t[4]); print(f'{x:.2f}',len(L),L[:6])
            if L and 'pic' in sys.argv:
                X,Y,W,H,_=L[0]; cx,cy=X+W//2,Y+H//2; h,w=a.shape; x0=int(np.clip(cx-150,0,w-300)); y0=int(np.clip(cy-100,0,h-200)); q=cv2.cvtColor(a[y0:y0+200,x0:x0+300],cv2.COLOR_GRAY2BGR); t=thin[y0:y0+200,x0:x0+300]>0; q[t]=(0,0,255); q=cv2.resize(q,None,fx=1.6,fy=1.6,interpolation=cv2.INTER_NEAREST); cv2.putText(q,f'{x:.2f} {X},{Y}',(6,22),0,.6,(0,140,0),2); pics.append(q)
        print('total',tot)
        if pics:
            while len(pics)%4: pics.append(np.zeros_like(pics[0]))
            cv2.imwrite(O+'slits.jpg',np.vstack([np.hstack(pics[i:i+4]) for i in range(0,len(pics),4)]),[1,90])
        await b.close()
asyncio.run(main())

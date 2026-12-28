# cracks: thin lines where the eye falls much deeper than on both sides. usage: deep.py from,to,step [pic]
import asyncio,cv2,numpy as np,sys,base64,os
from playwright.async_api import async_playwright
O='/home/claude/og/out/'; a0,a1,st=[float(v) for v in sys.argv[1].split(',')]; MINL=int(os.environ.get('MINL','8'))
MAT=['board','panel','floor','cut','steel','ply','zinc','rust','gravel','earth','lime','plaster','paint','panelR','cast','terrazzo','blind','pine','pineX','pineZ','oak','oakX','oakZ','oakY','brass','redpaint','black','rope','white','glass','linen','brick','rubble','larch','tile','green','sand','pool','boardS','ochre','clay','block']
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(channel='chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=await b.new_page(viewport={'width':1512,'height':827},device_scale_factor=2); pg.on('console',lambda m:print('LOG',m.text[:400]) if m.type=='error' and '404' not in m.text else None); await pg.goto('http://127.0.0.1:8102/index.html?dev&rest=0&freeze&sh=64&nl=4')
        for _ in range(900):
            if 'full' in await pg.evaluate('document.documentElement.className'): break
            await pg.wait_for_timeout(200)
        await pg.evaluate("""(()=>{ const S=OG.SH,E=OG.E,P=OG.Prog,gl=document.querySelector('#gl').getContext('webgl2'); const D={NL:4,TWOSH:1}; const Q='out vec2 uv;void main(){vec2 p=vec2((gl_VertexID<<1)&2,gl_VertexID&2);uv=p;gl_Position=vec4(p*2.-1.,0.,1.);}';
          const end=(s,t)=>{ const i=s.lastIndexOf('}'); return s.slice(0,i)+t+' }'; }; const F=(d)=>new P(S.ARCH_VS,end(S.ARCH_FS,' o=vec4(length(vP-uEye),float(vM.x)+1.,float(vM.y),1.);'),{...D,...d}); const L=(v,f)=>new P(v,end(f,' o=vec4(-1.,0.,0.,1.);'),D);
          E.P.arch=F({LM:1,PAINT:1}); E.P.prop=F({PROBE:1}); E.P.model=F({LM:1,MODEL:1}); E.P.aged=F({LM:1,PAINT:1,AGE:1}); E.P.hole=F({LM:1,HOLE:1}); E.P.trunk=L(S.TRUNK_VS,S.TRUNK_FS); E.P.leaf=L(S.LEAF_VS,S.LEAF_FS); E.P.slab=new P(Q,'in vec2 uv; out vec4 o; void main(){ o=vec4(.5,0.,0.,1.); }',{}); E.drawSky=()=>{};
          const C=new P(Q,'uniform sampler2D uC; uniform int uW; in vec2 uv; out vec4 o; void main(){ vec4 v=texelFetch(uC,ivec2(gl_FragCoord.xy),0); if(uW==0){ float d=clamp(v.x<0.?0.:v.x==0.?250.:v.x,0.,255.)*256.; o=vec4(floor(d/256.),mod(floor(d),256.),v.x<0.?255.:0.,255.)/255.; } else o=vec4(v.y,v.z,0.,255.)/255.; }',{});
          E.mode=0; E.post=(s,c)=>{ gl.bindFramebuffer(gl.FRAMEBUFFER,null); gl.viewport(0,0,E.W,E.H); C.use().set({uC:s,uW:E.mode}); gl.drawArrays(gl.TRIANGLES,0,3); }; })()""")
        async def shot(x,m):
            d=await pg.evaluate(f"(()=>{{ OG.E.mode={m}; const S=OG.S; const st=OG.state({x:.4f},[0,0],S); OG.render(st); return document.querySelector('#gl').toDataURL('image/png'); }})()"); return cv2.imdecode(np.frombuffer(base64.b64decode(d.split(',')[1]),np.uint8),1)
        tot=0; pics=[]
        for x in np.arange(a0,a1+1e-6,st):
            a=await shot(x,0); D=a[...,2].astype(np.float32)+a[...,1].astype(np.float32)/256; fol=cv2.dilate((a[...,0]>128).astype(np.uint8),np.ones((21,21),np.uint8)); T=np.zeros(D.shape,np.uint8)
            for kk in ((1,5),(5,1)):
                op=cv2.dilate(cv2.erode(D,np.ones(kk,np.uint8)),np.ones(kk,np.uint8)); T|=((D-op)>.05+.012*op).astype(np.uint8)
            T&=(1-fol); n,l,s,c=cv2.connectedComponentsWithStats(T,connectivity=8); L=[(i,)+tuple(int(v) for v in s[i]) for i in range(1,n) if max(s[i][2],s[i][3])>=MINL and s[i][4]>=.5*max(s[i][2],s[i][3])]
            if not L: continue
            L.sort(key=lambda t:-t[5]); tot+=len(L); g=await shot(x,1); R=[]
            SOL=('board','panel','floor','cut','cast','lime','terrazzo','plaster','oak','larch','sky')
            for (i,X,Y,W,H,A) in L[:60]:
                yy,xx=np.nonzero(l==i); k=len(yy)//2; u,v=int(xx[k]),int(yy[k]); q=g[v,u]; vert=H>W; n1=g[v,max(u-3,0)] if vert else g[max(v-3,0),u]; n2=g[v,min(u+3,g.shape[1]-1)] if vert else g[min(v+3,g.shape[0]-1),u]; nm=lambda t: f'{MAT[int(t[2])-1] if t[2] else "sky"}{int(t[1])}'; A1,A2=nm(n1),nm(n2); ok=all(any(t.startswith(k) for k in SOL) for t in (A1,A2)) and not (A1=='sky0' or A2=='sky0'); 
                if ok or 'all' in sys.argv: R.append(f'({X},{Y} {W}x{H} {A1}|{nm(q)}|{A2} {D[v,u]:.1f})')
            R and print(f'{x:.2f}',len(L),' '.join(R[:9]))
            if 'pic' in sys.argv:
                _,X,Y,W,H,_=L[0]; cx,cy=X+W//2,Y+H//2; h,w=D.shape; x0=int(np.clip(cx-150,0,w-300)); y0=int(np.clip(cy-100,0,h-200)); q=cv2.cvtColor(np.clip(D[y0:y0+200,x0:x0+300]*12,0,255).astype(np.uint8),cv2.COLOR_GRAY2BGR); q[T[y0:y0+200,x0:x0+300]>0]=(0,0,255); q=cv2.resize(q,None,fx=1.6,fy=1.6,interpolation=cv2.INTER_NEAREST); cv2.putText(q,f'{x:.2f} {X},{Y}',(6,22),0,.6,(0,255,0),2); pics.append(q)
        print('total',tot)
        if pics:
            while len(pics)%4: pics.append(np.zeros_like(pics[0]))
            cv2.imwrite(O+'deep.jpg',np.vstack([np.hstack(pics[i:i+4]) for i in range(0,len(pics),4)]),[1,90])
        await b.close()
asyncio.run(main())

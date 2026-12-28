# thin dark or bright hairs in the real picture. usage: hair.py from,to,step
import asyncio,cv2,numpy as np,sys,base64,os
from playwright.async_api import async_playwright
O='/home/claude/og/out/'; a0,a1,st=[float(v) for v in sys.argv[1].split(',')]; MINL=int(os.environ.get('MINL','10')); MAT=['board','panel','floor','cut','steel','ply','zinc','rust','gravel','earth','lime','plaster','paint','panelR','cast','terrazzo','blind','pine','pineX','pineZ','oak','oakX','oakZ','oakY','brass','redpaint','black','rope','white','glass','linen','brick','rubble','larch','tile','green','sand','pool','boardS','ochre','clay','block']
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(channel='chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=await b.new_page(viewport={'width':1512,'height':827},device_scale_factor=2); pg.on('console',lambda m:print('LOG',m.text[:400]) if m.type=='error' and '404' not in m.text else None); await pg.goto('http://127.0.0.1:8102/index.html?dev&rest=0&freeze&sh=512&nl=4')
        for _ in range(900):
            if 'full' in await pg.evaluate('document.documentElement.className'): break
            await pg.wait_for_timeout(200)
        await pg.evaluate("""(()=>{ const S=OG.SH,E=OG.E,P=OG.Prog,gl=document.querySelector('#gl').getContext('webgl2'); E.real={...E.P}; const D={NL:4,TWOSH:1}; const Q='out vec2 uv;void main(){vec2 p=vec2((gl_VertexID<<1)&2,gl_VertexID&2);uv=p;gl_Position=vec4(p*2.-1.,0.,1.);}'; const end=(s,t)=>{ const i=s.lastIndexOf('}'); return s.slice(0,i)+t+' }'; };
          const F=(d)=>new P(S.ARCH_VS,end(S.ARCH_FS,' o=vec4(float(vM.x)+1.,float(vM.y),0.,1.);'),{...D,...d}), L=(v,f)=>new P(v,end(f,' o=vec4(0.,0.,1.,1.);'),D); E.ids={...E.P,arch:F({LM:1,PAINT:1}),prop:F({PROBE:1}),model:F({LM:1,MODEL:1}),aged:F({LM:1,PAINT:1,AGE:1}),hole:F({LM:1,HOLE:1}),trunk:L(S.TRUNK_VS,S.TRUNK_FS),leaf:L(S.LEAF_VS,S.LEAF_FS),slab:new P(Q,'in vec2 uv; out vec4 o; void main(){ o=vec4(0.); }',{})};
          const C=new P(Q,'uniform sampler2D uC; in vec2 uv; out vec4 o; void main(){ o=vec4(texelFetch(uC,ivec2(gl_FragCoord.xy),0).rgb/vec3(255.,255.,1.),1.); }',{}); const sky=E.drawSky.bind(E), post=E.post.bind(E); E.mode=0; E.drawSky=(...a)=>E.mode?0:sky(...a); E.post=(s,c)=>{ if(!E.mode) return post(s,{...c,bloom:0}); gl.bindFramebuffer(gl.FRAMEBUFFER,null); gl.viewport(0,0,E.W,E.H); C.use().set({uC:s}); gl.drawArrays(gl.TRIANGLES,0,3); }; })()""")
        async def shot(x,m):
            d=await pg.evaluate(f"(()=>{{ OG.E.mode={m}; OG.E.P=OG.E.mode?OG.E.ids:OG.E.real; const S=OG.S; const st=OG.state({x:.4f},[0,0],S); for(let k=0;k<({m}?1:6);k++){{ OG.render(st); if(OG.E.settled) break; }} return document.querySelector('#gl').toDataURL('image/png'); }})()"); return cv2.imdecode(np.frombuffer(base64.b64decode(d.split(',')[1]),np.uint8),1)
        SOL=('board','panel','floor','cut','cast','lime','terrazzo','plaster','oak'); tot=0
        for x in np.arange(a0,a1+1e-6,st):
            a=await shot(x,0); g=await shot(x,1); Y=cv2.GaussianBlur(cv2.cvtColor(a,cv2.COLOR_BGR2GRAY),(1,1),0).astype(np.float32); fol=cv2.dilate((g[...,0]>128).astype(np.uint8),np.ones((15,15),np.uint8)); R=[]
            for nm,sg in (('dark',1),('light',-1)):
                T=np.zeros(Y.shape,np.uint8)
                for kk in ((1,5),(5,1)):
                    k=np.ones(kk,np.uint8); th=(cv2.erode(cv2.dilate(Y,k),k)-Y) if sg>0 else (Y-cv2.dilate(cv2.erode(Y,k),k)); T|=(th>(34 if sg>0 else 40)).astype(np.uint8)
                T&=(1-fol); n,l,s,c=cv2.connectedComponentsWithStats(T,connectivity=8)
                for i in range(1,n):
                    X,Yy,W,H,A=[int(v) for v in s[i]]
                    if max(W,H)<MINL or min(W,H)>max(3,.45*max(W,H)): continue
                    yy,xx=np.nonzero(l[Yy:Yy+H,X:X+W]==i); k=len(yy)//2; u,v=X+int(xx[k]),Yy+int(yy[k]); vert=H>W; f=lambda t:f'{MAT[int(t[2])-1] if t[2] else "sky"}{int(t[1])}'; n1=f(g[v,max(u-4,0)] if vert else g[max(v-4,0),u]); n2=f(g[v,min(u+4,g.shape[1]-1)] if vert else g[min(v+4,g.shape[0]-1),u]); q=f(g[v,u])
                    if n1.startswith(SOL) and n2.startswith(SOL) and not (q==n1==n2) and not q.startswith(('steel','rust','rope','zinc','brass','redpaint','pine','sky','ply')): R.append((A,f'{nm}({X},{Yy} {W}x{H} {n1}|{q}|{n2} {int(Y[v,u])})'))
            R.sort(key=lambda t:-t[0]); tot+=len(R); R and print(f'{x:.2f}',len(R),' '.join(t for _,t in R[:8]))
        print('total',tot); await b.close()
asyncio.run(main())

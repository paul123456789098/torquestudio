# what is under a pixel: prints material and object numbers. usage: pick.py p x,y x,y ... (retina pixels)
import asyncio,sys,cv2,numpy as np,base64
from playwright.async_api import async_playwright
sys.path.insert(0,'/home/claude/og/site/tools'); x=float(sys.argv[1]); PT=[tuple(int(v) for v in a.split(',')) for a in sys.argv[2:]]
MAT=['board','panel','floor','cut','steel','ply','zinc','rust','gravel','earth','lime','plaster','paint','panelR','cast','terrazzo','blind','pine','pineX','pineZ','oak','oakX','oakZ','oakY','brass','redpaint','black','rope','white','glass','linen','brick','rubble','larch','tile','green','sand','pool','boardS','ochre','clay','block']
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(channel='chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=await b.new_page(viewport={'width':1512,'height':827},device_scale_factor=2); pg.on('console',lambda m:print('LOG',m.text[:400]) if m.type=='error' and '404' not in m.text else None); await pg.goto('http://127.0.0.1:8102/index.html?dev&rest=0&freeze&sh=64&nl=4')
        for _ in range(900):
            if 'full' in await pg.evaluate('document.documentElement.className'): break
            await pg.wait_for_timeout(200)
        await pg.evaluate("""(()=>{ const S=OG.SH,E=OG.E,P=OG.Prog; const D={NL:4,TWOSH:1}; const end=s=>{ const i=s.lastIndexOf('}'); return s.slice(0,i)+' o=vec4(floor(float(vM.x)+.5)*6.+3.,floor(float(vM.y)/16.)*16.+8.,mod(float(vM.y),16.)*16.+8.,255.)/255.; o.rgb=o.rgb*o.rgb; }'; }; const F=(d)=>new P(S.ARCH_VS,end(S.ARCH_FS),{...D,...d});
          E.P.arch=F({LM:1,PAINT:1}); E.P.prop=F({PROBE:1}); E.P.model=F({LM:1,MODEL:1}); E.P.aged=F({LM:1,PAINT:1,AGE:1}); E.P.hole=F({LM:1,HOLE:1}); E.drawSky=()=>{}; E.P.copy2=new P('out vec2 uv;void main(){vec2 p=vec2((gl_VertexID<<1)&2,gl_VertexID&2);uv=p;gl_Position=vec4(p*2.-1.,0.,1.);}','uniform sampler2D uC; uniform vec4 uRg; in vec2 uv; out vec4 o; void main(){ ivec2 q=ivec2(gl_FragCoord.xy); o=vec4(sqrt(max(texelFetch(uC,q,0).rgb,0.)),1.); }',{});
          E.post=(s,c)=>{ const gl=document.querySelector('#gl').getContext('webgl2'); gl.bindFramebuffer(gl.FRAMEBUFFER,null); gl.viewport(0,0,E.W,E.H); E.P.copy2.use().set({uC:s}); gl.drawArrays(gl.TRIANGLES,0,3); }; })()""")
        await pg.evaluate(f"(()=>{{ const S=OG.S; const st=OG.state({x:.4f},[0,0],S); OG.render(st); }})()"); d=await pg.evaluate("document.querySelector('#gl').toDataURL('image/png')"); a=cv2.imdecode(np.frombuffer(base64.b64decode(d.split(',')[1]),np.uint8),1); print(a.shape)
        for (u,v) in PT:
            for dy in range(-3,4):
                q=a[v+dy,u].astype(int); m=int(round((q[2]-3)/6)); print((u,v+dy),MAT[m] if 0<=m<len(MAT) and q.sum()>0 else '-',int(q[1]//16*16+q[0]//16),q.tolist(),end=' | ')
            print()
        await b.close()
asyncio.run(main())

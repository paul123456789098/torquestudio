import asyncio,cv2,numpy as np,sys,base64
from playwright.async_api import async_playwright
O='/home/claude/og/out/'; P=[float(x) for x in sys.argv[1].split(',')]; cols=int(sys.argv[2]) if len(sys.argv)>2 else 3
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(channel='chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=await b.new_page(viewport={'width':1512,'height':827}); await pg.goto('http://127.0.0.1:8102/index.html?dev&rest=0&freeze&sh=64&nl=4')
        for _ in range(900):
            if 'full' in await pg.evaluate('document.documentElement.className'): break
            await pg.wait_for_timeout(200)
        await pg.evaluate("(()=>{ OG.E.P.sky=new OG.Prog('out vec2 uv;void main(){vec2 p=vec2((gl_VertexID<<1)&2,gl_VertexID&2);uv=p;gl_Position=vec4(p*2.-1.,1.,1.);}','in vec2 uv; out vec4 o; void main(){ o=vec4(60.,0.,60.,1.); }'); })()")
        T=[]
        for x in P:
            await pg.evaluate(f"(()=>{{ const S=OG.S; const st=OG.state({x:.3f},[0,0],S); for(let i=0;i<4;i++) OG.render(st); }})()"); d=await pg.evaluate("document.querySelector('#gl').toDataURL('image/jpeg',.95)"); a=cv2.imdecode(np.frombuffer(base64.b64decode(d.split(',')[1]),np.uint8),1); cv2.putText(a,f'{x:.2f}',(20,50),0,1.4,(0,255,255),3); T.append(cv2.resize(a,(1512//cols*1,827*1512//cols//1512) if cols>1 else (1512,827),interpolation=cv2.INTER_AREA))
        rows=[np.hstack(T[i:i+cols]+[np.zeros_like(T[0])]*(cols-len(T[i:i+cols]))) for i in range(0,len(T),cols)]; cv2.imwrite(O+'leak.jpg',np.vstack(rows),[1,90]); await b.close()
asyncio.run(main())

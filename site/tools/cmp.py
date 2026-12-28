# live picture next to the Blender reference with the same camera. usage: cmp.py z1:0,z2:0 [amb,bnc|page] [cols]
import asyncio,sys,cv2,numpy as np,base64,os
from playwright.async_api import async_playwright
O='/home/claude/og/out/'; L=[(a.split(':')[0],int(a.split(':')[1])) for a in sys.argv[1].split(',')]; AB=sys.argv[2] if len(sys.argv)>2 else '1,1'; cols=int(sys.argv[3]) if len(sys.argv)>3 else 1; W,H=1008,551
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(channel='chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=await b.new_page(viewport={'width':W,'height':H}); pg.on('console',lambda m:print('LOG',m.text[:400]) if m.type=='error' and '404' not in m.text else None); await pg.goto('http://127.0.0.1:8102/index.html?dev&rest=0&freeze&sh=1024&nl=16')
        for _ in range(900):
            if 'full' in await pg.evaluate('document.documentElement.className') or 'plain' in await pg.evaluate('document.documentElement.className'): break
            await pg.wait_for_timeout(200)
        T=[]
        for z,i in L:
            d=await pg.evaluate(f"""(()=>{{ const E=OG.E,Z=E.Z['{z}'],r=OG.A.ix.zones['{z}'].refs[{i}]; const K=[[0,[1,.42,.16],4.2],[7,[1,.62,.32],5.2],[14,[1,.72,.45],6.0],[22,[1,.78,.55],6.45],[30,[1,.82,.62],6.7],[45,[1,.87,.70],7],[90,[1,.87,.70],7]]; let j=1; while(K[j][0]<r.el) j++; const a=K[j-1],b=K[j],k=(r.el-a[0])/(b[0]-a[0]); const lt=OG.A.ix.zones['{z}'].light; const sun={{az:r.az,el:r.el,col:lt.c,pow:lt.p}}; const keep=[Z.amb,Z.bnc,Z.sun]; if('{AB}'!=='page'){{ [Z.amb,Z.bnc]=[{AB if AB!='page' else '1,1'}]; }} Z.sun=sun; E.no++; const s=E.sunOf(Z); const T=E.shadow(Z,'cmp'+Math.random(),Z.box,s); for(let q=0;q<5&&!T.full;q++) E.shadow(Z,T.want.split('|')[1],Z.box,s); const n=[r.look[0]-r.eye[0],r.look[1]-r.eye[1],r.look[2]-r.eye[2]],l=Math.hypot(...n); E.frame({{eye:r.eye,dir:n.map(v=>v/l),fov:r.fov,shift:r.shift||0,ev:r.expo}},[{{z:Z,T}}]); [Z.amb,Z.bnc,Z.sun]=keep; return document.querySelector('#gl').toDataURL('image/jpeg',.95); }})()"""); a=cv2.imdecode(np.frombuffer(base64.b64decode(d.split(',')[1]),np.uint8),1); c=cv2.resize(cv2.imread(O+f'{z}_ref{i}.png'),(a.shape[1],a.shape[0]),interpolation=cv2.INTER_AREA); cv2.putText(a,f'{z}:{i} live',(12,28),0,.7,(0,255,255),2); T.append(np.hstack([a,c]))
        while len(T)%cols: T.append(np.zeros_like(T[0]))
        cv2.imwrite(O+'cmp.jpg',np.vstack([np.hstack(T[k:k+cols]) for k in range(0,len(T),cols)]),[1,88]); await b.close()
asyncio.run(main())

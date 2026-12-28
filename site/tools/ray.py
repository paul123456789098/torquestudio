# where a pixel of the page lies on the floor and what stands between it and the sun. usage: ray.py p y zone x,y [x,y ...]
import asyncio,sys,json,numpy as np
from playwright.async_api import async_playwright
x=float(sys.argv[1]); Y=float(sys.argv[2]); zn=sys.argv[3]; PT=[tuple(float(v) for v in a.split(',')) for a in sys.argv[4:]]; W,H=3024,1654
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(channel='chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=await b.new_page(viewport={'width':1512,'height':827}); await pg.goto('http://127.0.0.1:8102/index.html?dev&rest=0&freeze&sh=64&nl=4&dry')
        for _ in range(900):
            c=await pg.evaluate('document.documentElement.className')
            if 'full' in c or 'plain' in c: break
            await pg.wait_for_timeout(200)
        r=json.loads(await pg.evaluate(f"(()=>{{ const st=OG.state({x},[0,0],OG.S); const z=OG.E.Z['{zn}']; const c=OG.E.cam(st.cam,{W},{H}); const s=OG.E.sunOf(z); return JSON.stringify({{eye:st.cam.eye,fr:c.fr,rx:c.rx,ry:c.ry,rz:c.rz,L:s.L,az:s.az,el:s.el}}); }})()")); await b.close()
    e=np.array(r['eye']); L=np.array(r['L']); print('sun',round(r['az'],2),round(r['el'],2),L.round(4)); Q=[]
    for (u,v) in PT:
        a,b_,c,d=r['fr']; X=a+(c-a)*u/W; Yv=d+(b_-d)*v/H; dr=X*np.array(r['rx'])+Yv*np.array(r['ry'])-np.array(r['rz']); P=e+dr*((Y-e[1])/dr[1]); Q.append(P); print((u,v),'floor',P.round(3),'| to the sun, at y=-.9:',(P+L*((-.9-P[1])/L[1])).round(3),'y=-.65',(P+L*((-.65-P[1])/L[1])).round(3),'x=-15:',(P+L*((-15-P[0])/L[0])).round(3) if abs(L[0])>1e-6 else '')
    z=np.load(f'/home/claude/og/out/{zn}_geo.npz',allow_pickle=True); T=[z['p'].reshape(-1,3,3)]; N=['g%d'%o for o in z['o'].reshape(-1,3)[:,0]]
    s=np.load(f'/home/claude/og/out/{zn}_soup.npz',allow_pickle=True); T.append(s['p'][s['f']]); N+=['s%d'%o for o in s['g'][s['f'][:,0]]]; T=np.concatenate(T).astype(float)
    for P in Q:
        o=P+L*.01; e1,e2=T[:,1]-T[:,0],T[:,2]-T[:,0]; h=np.cross(L,e2); a=(e1*h).sum(1); f=1/np.where(np.abs(a)<1e-12,1e-12,a); q=o-T[:,0]; u=f*(q*h).sum(1); w=np.cross(q,e1); v=f*(w@L); t=f*(e2*w).sum(1); m=1e-3; near=(u>-.02)&(v>-.02)&(u+v<1.02)&(t>0); hit=(u>=0)&(v>=0)&(u+v<=1)&(t>0); print(' hits',[(N[i],round(float(t[i]),2)) for i in np.nonzero(hit)[0]][:6],' near',sorted({(N[i],round(float(t[i]),1)) for i in np.nonzero(near&~hit)[0]})[:8])
asyncio.run(main())

# what a pixel looks at: walks the ray through the triangles of the given rooms and lists every surface on its way. usage: rays.py p zone[,zone] x,y [x,y ...]  (pixels of a 1512x827 window)
import asyncio,sys,json,numpy as np
from playwright.async_api import async_playwright
x=float(sys.argv[1]); ZN=sys.argv[2].split(','); PT=[tuple(float(v) for v in a.split(',')) for a in sys.argv[3:]]; W,H=1512,827
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(channel='chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=await b.new_page(viewport={'width':W,'height':H}); await pg.goto('http://127.0.0.1:8102/index.html?dev&rest=0&freeze&sh=64&nl=4&dry')
        for _ in range(900):
            c=await pg.evaluate('document.documentElement.className')
            if 'full' in c or 'plain' in c: break
            await pg.wait_for_timeout(200)
        r=json.loads(await pg.evaluate(f"(()=>{{ const st=OG.state({x},[0,0],OG.S); const c=OG.E.cam(st.cam,{W},{H}); return JSON.stringify({{eye:st.cam.eye,fr:c.fr,rx:c.rx,ry:c.ry,rz:c.rz,list:st.list.map(q=>q.z||q)}}); }})()")); await b.close()
    e=np.array(r['eye']); print('eye',e.round(3),'rooms',r['list'])
    for zn in ZN:
        z=np.load(f'/home/claude/og/out/{zn}_geo.npz',allow_pickle=True); T=[z['p'].reshape(-1,3,3)]; N=['g%d'%o for o in z['o'].reshape(-1,3)[:,0]]
        s=np.load(f'/home/claude/og/out/{zn}_soup.npz',allow_pickle=True); T.append(s['p'][s['f']]); N+=['s%d'%o for o in s['g'][s['f'][:,0]]]; T=np.concatenate(T).astype(float); e1,e2=T[:,1]-T[:,0],T[:,2]-T[:,0]; nn=np.cross(e1,e2)
        for (u,v) in PT:
            a,b_,c,d=r['fr']; X=a+(c-a)*u/W; Yv=d+(b_-d)*v/H; dr=X*np.array(r['rx'])+Yv*np.array(r['ry'])-np.array(r['rz']); dr/=np.linalg.norm(dr); h=np.cross(dr,e2); aa=(e1*h).sum(1); f=1/np.where(np.abs(aa)<1e-14,1e-14,aa); q=e-T[:,0]; uu=f*(q*h).sum(1); w=np.cross(q,e1); vv=f*(w@dr); t=f*(e2*w).sum(1); hit=(uu>=0)&(vv>=0)&(uu+vv<=1)&(t>1e-4); i=np.nonzero(hit)[0]; i=i[np.argsort(t[i])]
            print(zn,(u,v),'dir',dr.round(3),[(N[k],round(float(t[k]),3),(e+dr*t[k]).round(3).tolist(),'front' if nn[k]@dr<0 else 'BACK') for k in i[:7]])
asyncio.run(main())

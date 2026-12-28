# film.py out_dir dpr fps part parts [from to] : the phone page as a screen recording, frame by frame
import sys,asyncio,json,math,os,time
from playwright.async_api import async_playwright
out,dpr,fps,part,parts=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]); W,H=390,844
K=float(os.environ.get('SPEED','.86'))
# y, seconds to get there, rest there
STOPS=[(0,0,2.75),(840,1.55,.05),(1300,1.05,.2),(2104,1.5,.6),(2760,1.0,.1),(3227,.85,.1),(5235,4.3,.5),(6420,1.7,.05),(6905,.95,1.15),(7545,.95,.15),(8200,.95,.12),(8830,.95,.12),(9640,1.1,.05),(10110,2.3,.05),(10760,1.1,.05),(11050,.8,.4),(11720,1.05,.25),(12390,1.0,.2),(13740,1.6,.25),(14690,1.15,.2),(15560,1.15,.1),(16960,1.45,.1),(17380,.8,.05),(18478,1.4,.65),(19060,.95,.15),(1e9,1.5,1.9)]
def bez(x,a=.36,b=.02,c=.16,d=1.):
    lo,hi=0.,1.
    for _ in range(30):
        t=(lo+hi)/2; X=3*(1-t)**2*t*a+3*(1-t)*t*t*c+t**3
        if X<x: lo=t
        else: hi=t
    return 3*(1-t)**2*t*b+3*(1-t)*t*t*d+t**3
def path(mx):
    seg=[]; t=0; y=0; marks={}
    for i,(Y,m,h) in enumerate(STOPS):
        Y=min(Y,mx); m*=K if i else 1
        if m: seg.append((t,t+m,y,Y)); t+=m
        marks[i]=t; seg.append((t,t+h,Y,Y)); t+=h; y=Y
    return seg,t,marks
def at(seg,t):
    for a,b,p,q in seg:
        if t<=b: return p if p==q else p+(q-p)*(bez((t-a)/(b-a),.3,.12,.62,.96) if b-a>1.9 else bez((t-a)/(b-a)))
    return seg[-1][3]
sm=lambda x:(lambda u:u*u*(3-2*u))(max(0,min(1,x)))
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader']); c=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=dpr,is_mobile=True,has_touch=True); pg=await c.new_page(); pg.on('pageerror',lambda e:print('ERR',str(e)[:400]))
        await pg.goto('http://localhost:8011/site/film.html?test'); await pg.wait_for_function("document.title=='ready'",timeout=240000); S=await pg.evaluate('__sec()'); mx=S['max']; seg,T,mk=path(mx); N=int(T*fps)
        if part==0: print('seconds',round(T,2),'frames',N,'marks',{k:round(v,2) for k,v in mk.items()},flush=True)
        rows=S['an']; 
        await pg.evaluate("""()=>{const d=document.createElement('div');d.id='fg';d.style.cssText='position:fixed;z-index:99;left:0;top:0;width:54px;height:54px;margin:-27px 0 0 -27px;border-radius:50%;background:rgba(16,26,52,.20);box-shadow:0 0 0 2px rgba(255,255,255,.75),0 4px 14px rgba(16,26,52,.18);opacity:0;pointer-events:none';document.body.append(d);
          const qm=(a,b)=>[a[3]*b[0]+a[0]*b[3]+a[1]*b[2]-a[2]*b[1],a[3]*b[1]-a[0]*b[2]+a[1]*b[3]+a[2]*b[0],a[3]*b[2]+a[0]*b[1]-a[1]*b[0]+a[2]*b[3],a[3]*b[3]-a[0]*b[0]-a[1]*b[1]-a[2]*b[2]];window.__qm=qm;
          const r=document.querySelector('#sl');window.__R=()=>{const q=r.getBoundingClientRect();return{t:q.top+scrollY,h:q.height,n:r.children.length}};
          window.__step=dt=>{for(const a of document.getAnimations()){if(a.__t===undefined){a.pause();a.__t=0}a.__t+=dt;const e=a.effect.getComputedTiming();if(a.__t>=e.endTime)a.finish();else a.currentTime=a.__t}}}""")
        R=await pg.evaluate('__R()'); dt=1/fps
        # the hand: turn the clover on the first screen, slide the glass over the print
        def hand(t):
            f=None
            a,b=1.0,1.75
            if a-.18<t<b+.22: u=sm((t-a)/(b-a)); f=(262-150*u,452-26*u,min(1,(t-a+.18)/.16,(b+.22-t)/.16))
            m8=mk[8]; a2,b2=m8+.22,m8+.92
            if a2-.18<t<b2+.2: u=sm((t-a2)/(b2-a2)); f=(X0-118*u,Y0-74*u,min(1,(t-a2+.18)/.16,(b2+.2-t)/.16))
            return f
        # simulate everything that has inertia from the first frame, so parts can be filmed separately
        q=[0,0,0,1.]; w=[0,0]; k=0; rod=None; X0=Y0=0; st=[]
        a=rows['s0']; sy8=STOPS[8][0]; X0=W/2+a['x']+.46*a['w']/2-14; Y0=a['y']-sy8+.40*a['w']/2-8
        qm=lambda a,b:[a[3]*b[0]+a[0]*b[3]+a[1]*b[2]-a[2]*b[1],a[3]*b[1]-a[0]*b[2]+a[1]*b[3]+a[2]*b[0],a[3]*b[2]+a[0]*b[1]-a[1]*b[0]+a[2]*b[3],a[3]*b[3]-a[0]*b[0]-a[1]*b[1]-a[2]*b[2]]
        def nrm(q): l=math.sqrt(sum(x*x for x in q)); return [x/l for x in q]
        lens=[0,0]; prev=None; hdr=''; sub=4
        for i in range(N):
            t=i*dt; y=at(seg,t); f=hand(t)
            for z in range(sub):
                h=dt/sub; tt=t-dt+h*(z+1); hold=1.0<=tt<=1.75
                if hold:
                    u0,u1=sm((tt-h-1.0)/.75),sm((tt-1.0)/.75); dx,dy=-150*(u1-u0),-26*(u1-u0); ax,ay=-dy*.0072,dx*.0072; l=math.hypot(ax,ay)
                    if l>1e-7: s_=math.sin(l/2); q=nrm(qm([ax/l*s_,ay/l*s_,0,math.cos(l/2)],q)); 
                    vv=-150*(sm((1.72-1.0)/.75)-sm((1.66-1.0)/.75))/.06; w=[0,vv*.0072*.55]; k=0
                else:
                    l=math.hypot(*w)
                    if l>.02: s_=math.sin(l*h/2); q=nrm(qm([w[0]/l*s_,w[1]/l*s_,0,math.cos(l*h/2)],q)); w=[x*math.exp(-h*2.1) for x in w]
                    k=min(1,k+h*.9); e=1-math.exp(-h*3.4*k*k); an=2*math.acos(max(-1,min(1,abs(q[3]))))
                    if an>.0008:
                        sg=1 if q[3]>=0 else -1; th=an/2; r=math.sin(th*(1-e))/math.sin(th) if th>1e-6 else 0; c2=math.cos(th*(1-e)); q=nrm([sg*q[0]*r,sg*q[1]*r,sg*q[2]*r,c2])
                    else: q=[0,0,0,1.]
            a2=mk[8]+.22; u=sm((t-a2)/.70); lens=[-118*u,-74*u]; lh=sm((t-a2)/.2)*(1-sm((t-a2-.78)/.3))
            tg=max(0,min(R['n']-1,math.floor((y+H*.36-R['t'])/(R['h']/R['n'])))); rod=tg if rod is None else rod+(tg-rod)*(1-math.exp(-dt*11))
            st.append((t,y,[round(x,5) for x in q],round(rod,4),min(1,t/1.9),f,[round(x,2) for x in lens],round(lh,3)))
        lim=[i for i in range(N) if (i//120)%parts==part]
        if os.environ.get('ONLY'): lim=[int(x) for x in os.environ['ONLY'].split(',')]
        if len(sys.argv)>7: lim=[i for i in lim if int(sys.argv[6])<=i<int(sys.argv[7])]
        last=-9; t0=time.time(); done=0
        for i in lim:
            fn=f'{out}/{i:05d}.jpg'
            async def put(j):
                t,y,q,rod,intro,f,l,lh=st[j]; g=json.dumps
                await pg.evaluate(f"""()=>{{scrollTo(0,{y});const L=__live().lens[0];L.x={l[0]};L.y={l[1]};L.h={lh};const f={g(f)},d=document.getElementById('fg');d.style.opacity=f?f[2]:0;if(f)d.style.transform=`translate(${{f[0]}}px,${{f[1]}}px) scale(${{1.25-.25*f[2]}})`}}""")
                return y,q,rod,intro
            if i!=last+1: # bring transitions to where they would be
                for j in range(max(0,i-36),i,6):
                    y,q,rod,intro=await put(j); await pg.evaluate("new Promise(r=>requestAnimationFrame(()=>r()))"); await pg.evaluate(f"__draw({y},1,{json.dumps(dict(q=q,rod=rod,intro=intro,lv=2))})"); await pg.evaluate(f"__step({6000/fps})")
            y,q,rod,intro=await put(i); await pg.evaluate("new Promise(r=>requestAnimationFrame(()=>r()))")
            await pg.evaluate(f"__draw({y},1,{json.dumps(dict(q=q,rod=rod,intro=intro))})"); await pg.evaluate(f"__step({1000/fps})"); await pg.screenshot(path=fn,type='jpeg',quality=93); last=i; done+=1
            if done%60==0: print(part,i,round((time.time()-t0)/done,2),'s/frame',flush=True)
        print(part,'done',done,round(time.time()-t0),flush=True); await b.close()
asyncio.run(main())

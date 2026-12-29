# vertical walk through the phone page. rec.py out.mp4 [from to fps]   : frames are made one by one with the page's own clock
import sys,time,subprocess,json
from playwright.sync_api import sync_playwright
out=sys.argv[1]; A=float(sys.argv[2]) if len(sys.argv)>2 else 0; B=float(sys.argv[3]) if len(sys.argv)>3 else 999; FPS=int(sys.argv[4]) if len(sys.argv)>4 else 30; W,H=390,844
JS=r"""()=>{const v=__v,S=n=>v.stages.find(s=>s.constructor.name===n),g=v.stages[0],st=S('Still'),wh=S('Wheel'),bd=S('Board'),ct=S('ContactM');const H=innerHeight,E=t=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2;
 const dr=S('Drum'),pr=S('Promo'),R=st.rail,it=st.pin+st.i0,span=(st.end-it)/4,D0=dr.at,P=[[0,0],[9.2,0],[11.2,g.s0+4],[13.0,g.s0+6],[14.3,R.a+H*.05],[17.5,R.b+H*.02],[19.7,it-H*.40],[21.5,it+span*.32],[22.7,it+span*.40],[23.8,it+span*1.34],[25.1,it+span*1.42],[26.2,it+span*2.34],[27.5,it+span*2.42],[28.6,it+span*3.34],[29.9,it+span*3.46],[32.3,D0+dr.L0+10],[38.6,D0+dr.S2-10],[40.3,D0+dr.S3],[44.8,wh.top-wh.wp[0]-6],[47.2,wh.top-wh.wp[1]],[48.3,wh.top+2]];
 const t0=48.3,t1=t0+4*1.45;for(let k=1;k<5;k++)P.push([t0+k*1.45-.62,wh.top+k*wh.stepPx-2],[t0+k*1.45,wh.top+k*wh.stepPx]);const F=bd.top-bd.fall[0];P.push([t1+.3,wh.top+4*wh.stepPx+1],[t1+2.8,wh.top+wh.ha+4],[t1+6.0,F-H*.02],[t1+7.5,bd.top+2],[t1+8.7,bd.top+bd.hold],[t1+12.4,bd.top+bd.h-H*1.0],[t1+14.9,ct.top+2],[t1+17.9,ct.top+4],[t1+20.4,document.documentElement.scrollHeight-H],[t1+21.4,document.documentElement.scrollHeight-H]);
 window.__end=t1+21.4;const Y=(()=>{const n=P.length,h=[],m=[],d=Array(n).fill(0);for(let i=0;i<n-1;i++){h[i]=P[i+1][0]-P[i][0];m[i]=(P[i+1][1]-P[i][1])/h[i]}
  for(let i=1;i<n-1;i++)if(m[i-1]*m[i]>0){const a=2*h[i]+h[i-1],b=h[i]+2*h[i-1];d[i]=(a+b)/(a/m[i-1]+b/m[i])}
  return t=>{for(let i=0;i<n-1;i++)if(t<=P[i+1][0]){const u=Math.max(0,(t-P[i][0])/h[i]),u2=u*u,u3=u2*u;return(2*u3-3*u2+1)*P[i][1]+(u3-2*u2+u)*h[i]*d[i]+(3*u2-2*u3)*P[i+1][1]+(u3-u2)*h[i]*d[i+1]}return P[n-1][1]}})();window.__Y=Y;
 g.t0=null;g.spin.forEach(s=>{s.a=0;s.v=0;s.run=null;s.b=0});window.__T=20000;window.__n=0;const hd=document.querySelector('#hdr');let ly=0;const did={};const once=(k,c,f)=>{if(c&&!did[k]){did[k]=1;f()}};
 const btn=document.querySelector('.bar .hold');
 window.__step=(t,dt)=>{const y=Y(t);__T+=dt*1000;scrollTo(0,y);if(y>ly+.5&&y>H*.12)hd.classList.add('up');if(y<8)hd.classList.remove('up');ly=y;
  once('h',t>2.9,()=>{g.mode='hold';g.hold=0;g.btn=btn;g.t0=-1e6});once('r',t>4.9,()=>{if(g.mode==='hold')g.mode='auto'});
  if(t>11.9&&t<12.3){const s=g.spin[1];s.v=5.2}
  // a hand spins the disc and presses the pads
  once('b0',t>t1+2.7,()=>{wh.vs=30});if(t>t1+3.4&&t<t1+5.0){wh.vs=Math.max(wh.vs,15);wh.drag={dial:0,mv:0,t:0,a:0};wh.hold=1;}else if(wh.drag)wh.drag=null;
  once('n2',t>t1+10.4,()=>bd.push(1,-30,.7));once('c',t>t1+15.3,()=>ct.spin());
  v.frame(__T,dt,y);return y}}"""
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); c=b.new_context(viewport={'width':W,'height':H},device_scale_factor=2,is_mobile=True,has_touch=True); g=c.new_page(); g.on('pageerror',lambda e:print('ERR',str(e)[:600],flush=True))
    g.goto('http://localhost:8111/page_rec.html?still=0&pr=2&ms=.8'); g.wait_for_function("document.title==='ok'||document.title==='err'",timeout=300000); print(g.title(),flush=True); g.evaluate(JS); end=min(B,g.evaluate('__end')); dt=1/FPS; n0=int(A*FPS)
    if A>0:   # run up to the start of this piece without taking pictures
        g.evaluate("([n,dt])=>{const a=Math.max(0,n-330);__T=20000+a*dt*1000;for(let i=a;i<n;i++)__step(i*dt,dt)}",[n0,dt])
    ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate',str(FPS),'-c:v','mjpeg','-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','17','-preset','medium','-movflags','+faststart',out],stdin=subprocess.PIPE); t0=time.time(); N=int(end*FPS)
    for i in range(n0,N):
        g.evaluate('([t,dt])=>__step(t,dt)',[i*dt,dt]); ff.stdin.write(g.screenshot(type='jpeg',quality=94,timeout=120000))
        if i%30==0: print(i,N,round(time.time()-t0),flush=True)
    ff.stdin.close(); ff.wait(); b.close(); print('done',out,round(time.time()-t0),flush=True)

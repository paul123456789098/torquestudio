# vertical walk through the phone page. rec.py out.mp4 [from to fps]   : frames are made one by one with the page's own clock
import sys,time,subprocess,json
from playwright.sync_api import sync_playwright
out=sys.argv[1]; A=float(sys.argv[2]) if len(sys.argv)>2 else 0; B=float(sys.argv[3]) if len(sys.argv)>3 else 999; FPS=int(sys.argv[4]) if len(sys.argv)>4 else 30; W,H=390,844
JS=r"""()=>{const v=__v,S=n=>v.stages.find(s=>s.constructor.name===n),g=v.stages[0],st=S('Still'),ln=S('Lane'),wh=S('Wheel'),bd=S('Board'),ct=S('ContactM');const H=innerHeight,E=t=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2;
 const it=st.pin+st.i0,span=(st.end-it)/4,P=[[0,0],[9.3,0],[11.3,g.s0+4],[13.5,g.s0+4],[15.5,st.pin+H*.03],[17.2,st.pin+H*.17],[18.6,it+span*.32],[19.9,it+span*.40],[21.0,it+span*1.34],[22.3,it+span*1.42],[23.4,it+span*2.34],[24.7,it+span*2.42],[25.8,it+span*3.34],[27.2,it+span*3.46],[33.0,ln.top+ln.ha-H*.62],[34.6,ln.top+ln.ha+H*.10],[38.6,ln.top+ln.ha+H*.86],[40.4,wh.top+2]];
 const t1=40.4+4*1.45;for(let k=1;k<5;k++)P.push([40.4+k*1.45-.62,wh.top+k*wh.stepPx-2],[40.4+k*1.45,wh.top+k*wh.stepPx]);P.push([t1+.3,wh.top+4*wh.stepPx+1],[t1+2.5,wh.top+wh.ha+4],[t1+5.9,wh.top+wh.ha+H*.28],[t1+7.5,bd.top-6],[t1+8.3,bd.top+H*.04],[t1+12.0,bd.top+bd.h-H*1.02],[t1+14.6,ct.top+2],[t1+19.8,ct.top+2]);
 window.__end=t1+19.8;const Y=(()=>{const n=P.length,h=[],m=[],d=Array(n).fill(0);for(let i=0;i<n-1;i++){h[i]=P[i+1][0]-P[i][0];m[i]=(P[i+1][1]-P[i][1])/h[i]}
  for(let i=1;i<n-1;i++)if(m[i-1]*m[i]>0){const a=2*h[i]+h[i-1],b=h[i]+2*h[i-1];d[i]=(a+b)/(a/m[i-1]+b/m[i])}
  return t=>{for(let i=0;i<n-1;i++)if(t<=P[i+1][0]){const u=Math.max(0,(t-P[i][0])/h[i]),u2=u*u,u3=u2*u;return(2*u3-3*u2+1)*P[i][1]+(u3-2*u2+u)*h[i]*d[i]+(3*u2-2*u3)*P[i+1][1]+(u3-u2)*h[i]*d[i+1]}return P[n-1][1]}})();window.__Y=Y;
 g.t0=null;g.up=0;g.fade=0;g.lamp=[0,0,0,0,0];g.spin.forEach(s=>{s.a=0;s.v=0;s.run=null;s.b=0});window.__T=20000;window.__n=0;const hd=document.querySelector('#hdr');let ly=0;const did={};const once=(k,c,f)=>{if(c&&!did[k]){did[k]=1;f()}};
 const btn=document.querySelector('.bar .hold');
 window.__step=(t,dt)=>{const y=Y(t);__T+=dt*1000;scrollTo(0,y);if(y>ly+.5&&y>H*.12)hd.classList.add('up');if(y<8)hd.classList.remove('up');ly=y;
  once('h',t>2.9,()=>{g.mode='hold';g.hold=0;g.btn=btn;g.t0=-1e6});once('r',t>4.9,()=>{if(g.mode==='hold')g.mode='auto'});
  if(t>11.9&&t<12.3){const s=g.spin[1];s.v=5.2}
  // a hand spins the disc and presses the pads
  once('b0',t>t1+2.7,()=>{wh.vs=30});if(t>t1+3.4&&t<t1+5.0){wh.vs=Math.max(wh.vs,15);wh.drag={dial:0,mv:0,t:0,a:0};wh.hold=1;}else if(wh.drag)wh.drag=null;
  once('n',t>t1+9.2,()=>bd.push(0,34,.6));once('n2',t>t1+10.6,()=>bd.push(1,-30,.7));once('c',t>t1+15.4,()=>ct.spin());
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

# numbers of the flow at window places: t_peek.py "shot:frame" "x,y;x,y" (css px of a 390x844 phone)
import sys,http.server,threading,os,json
from playwright.sync_api import sync_playwright
os.chdir('/home/claude/f/site')
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),Q); threading.Thread(target=srv.serve_forever,daemon=True).start(); port=srv.server_address[1]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); g=b.new_page(viewport={'width':390,'height':844}); g.goto(f'http://127.0.0.1:{port}/dev_pt.html'); g.wait_for_function('document.documentElement.classList.contains("on")',timeout=60000); g.evaluate('info.free=1')
    x=sys.argv[1]; v=g.evaluate('([s,k])=>F.vhOf(s,k)',[x.split(':')[0],float(x.split(':')[1])]); g.evaluate('v=>go(v,900)',v); g.wait_for_timeout(5000); g.evaluate('snap(()=>{info.f=.01})')
    for q in sys.argv[2].split(';'):
        X,Y=map(float,q.split(','))
        r=g.evaluate('''([x,y])=>{const gl=L.gl,px=Math.floor(x/390*L.fw),py=Math.floor((1-y/844)*L.fh),o={};const rd=(f,a)=>{gl.bindFramebuffer(gl.FRAMEBUFFER,f);gl.readBuffer(a);const d=new Float32Array(4);gl.readPixels(px,py,1,1,gl.RGBA,gl.FLOAT,d);return [...d].map(v=>+v.toFixed(4))};o.A0=rd(L.fb,gl.COLOR_ATTACHMENT0);o.A1=rd(L.fb,gl.COLOR_ATTACHMENT1);o.ti=rd(L.fi,gl.COLOR_ATTACHMENT0);o.tj=rd(L.fj,gl.COLOR_ATTACHMENT0);
          const c=L.crop,T=[c[0]+x/390*c[2],c[1]+y/844*c[3]];const dat=(e,s)=>{const o_=R.F[e],d=o_.s.data[o_.i],i=Math.min(223,Math.max(0,Math.floor(s[0]*224))),j=Math.min(447,Math.max(0,Math.floor(s[1]*448))),n=(j*224+i)*4;return [o_.m.k,i,j,d[n],(d[n+1]|d[n+2]<<8),+Math.pow(2,((d[n+1]|d[n+2]<<8)-256)/128).toFixed(2)]};
          const P=F.pair(F.where(S.y/(innerHeight/100)));o.T=T.map(v=>+v.toFixed(4));o.di=dat(P.i,[T[0]+o.ti[0],T[1]+o.ti[1]]);o.dj=dat(P.j,[T[0]+o.tj[0],T[1]+o.tj[1]]);o.here=[dat(P.i,T),dat(P.j,T)];return o}''',[X,Y]); print(q,json.dumps(r))
    b.close()

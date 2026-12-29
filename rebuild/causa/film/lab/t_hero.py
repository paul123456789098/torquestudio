# the first screen with the disc held at places: t_hero.py out.jpg x0,y0,x1,y1(crop at 2x) X,X,…
import sys,http.server,threading,os,base64,numpy as np,cv2
from playwright.sync_api import sync_playwright
os.chdir('/home/claude/f/site')
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),Q); threading.Thread(target=srv.serve_forever,daemon=True).start(); port=srv.server_address[1]
c=[int(v) for v in sys.argv[2].split(',')]; R=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); g=b.new_page(viewport={'width':1512,'height':827},device_scale_factor=2); g.on('pageerror',lambda e:print('!',e)); g.goto(f'http://127.0.0.1:{port}/dev.html'); g.wait_for_function('document.documentElement.dataset.ready',timeout=60000); g.wait_for_function('document.documentElement.classList.contains("on")',timeout=60000); g.wait_for_function("R.tex.size>=31",timeout=60000); g.wait_for_timeout(500)
    for x in sys.argv[3].split(','):
        r=g.evaluate('''async X=>{ st.hand='disc'; st.Xt=X; st.X=X; st.Xv=0; info.par=0; await new Promise(r=>setTimeout(r,700)); st.X=X; st.Xv=0; return snap(()=>{st.X=X;st.Xv=0}) }''',float(x)); a=cv2.imdecode(np.frombuffer(base64.b64decode(r.split(',')[1]),np.uint8),1); q=a[c[1]:c[3],c[0]:c[2]].copy(); cv2.putText(q,x,(8,26),0,.8,(0,0,255),2); R.append(q)
    b.close()
n=4
while len(R)%n: R.append(np.zeros_like(R[0]))
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(R[i:i+n]) for i in range(0,len(R),n)]),[1,92])

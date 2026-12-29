# the disc in the cradle at given angles: t_bowl.py out_%.jpg "phi,phi" dpr
import sys,http.server,threading,os,base64
from playwright.sync_api import sync_playwright
os.chdir('/home/claude/f/site')
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),Q); threading.Thread(target=srv.serve_forever,daemon=True).start(); port=srv.server_address[1]
out,L,d=sys.argv[1],[float(x) for x in sys.argv[2].split(',')],float(sys.argv[3])
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); g=b.new_page(viewport={'width':390,'height':844},device_scale_factor=d); g.on('console',lambda m:print('·',m.text[:600]) if 'Driver Message' not in m.text and 'favicon' not in m.text else None); g.goto(f'http://127.0.0.1:{port}/dev_pt.html'); g.wait_for_function('document.documentElement.classList.contains("on")',timeout=60000); g.evaluate('go(Z.bowl[0]+100,900)'); g.wait_for_timeout(5000)
    if os.environ.get('DISC0'): g.evaluate('v=>{L.disc0=v}',int(os.environ['DISC0']))
    for n,x in enumerate(L):
        g.evaluate('x=>{st.hand="swing";st.Xt=x;st.phi=x;info.free=1}',x)
        for _ in range(3): r=g.evaluate('x=>snap(()=>{st.hand="swing";st.Xt=x;st.phi=x;info.f=.001})',x)
        open(out.replace('%',str(n)),'wb').write(base64.b64decode(r.split(',')[1]))
    b.close()

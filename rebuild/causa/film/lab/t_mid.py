# a state between two pictures, at the size of the screen: t_mid.py shot "p1,p2" out% [dpr] [grain]
import sys,http.server,threading,os,time
from playwright.sync_api import sync_playwright
os.chdir('/home/claude/f/site')
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),Q); threading.Thread(target=srv.serve_forever,daemon=True).start(); port=srv.server_address[1]
s,ps,out=sys.argv[1],[float(v) for v in sys.argv[2].split(',')],sys.argv[3]; d=float(sys.argv[4]) if len(sys.argv)>4 else 1; gr=float(sys.argv[5]) if len(sys.argv)>5 else .0; hd=eval(sys.argv[6]) if len(sys.argv)>6 else None
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); g=b.new_page(viewport={'width':1512,'height':827},device_scale_factor=d); g.on('console',lambda m:print('·',m.text[:600]) if 'Driver Message' not in m.text and 'favicon' not in m.text else None); g.on('pageerror',lambda e:print('!',e)); g.goto(f'http://127.0.0.1:{port}/test.html?s={s}&d={d}'); g.wait_for_function('window.ready',timeout=60000)
    for v in ps: t=g.evaluate('([v,g,h])=>show(v,{grain:g,...(h?{held:h}:{})})',[v,gr,hd]); g.wait_for_timeout(150); g.screenshot(path=out.replace('%','%g'%v),type='png'); print(v,round(t))
    b.close()

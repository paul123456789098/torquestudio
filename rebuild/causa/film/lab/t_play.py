# look at the player: t_play.py shots "p,p2,..." out [json options] [w h d]
import sys,json,asyncio,http.server,threading,functools,os
from playwright.sync_api import sync_playwright
os.chdir('/home/claude/f/site'); H=functools.partial(http.server.SimpleHTTPRequestHandler,directory='.'); H.log_message=lambda *a:None
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),Q); threading.Thread(target=srv.serve_forever,daemon=True).start(); port=srv.server_address[1]
shots,ps,out=sys.argv[1],[float(v) for v in sys.argv[2].split(',')],sys.argv[3]; o=json.loads(sys.argv[4]) if len(sys.argv)>4 else {}; w,h,d=(int(sys.argv[5]),int(sys.argv[6]),float(sys.argv[7])) if len(sys.argv)>5 else (1512,827,1)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CH') or None,args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required']); g=b.new_page(viewport={'width':w,'height':h}); g.on('console',lambda m:print('·',m.text[:400])); g.on('pageerror',lambda e:print('!',e)); g.goto(f'http://127.0.0.1:{port}/test.html?s={shots}&d={d}'); g.wait_for_function('window.ready',timeout=60000)
    for i,q in enumerate(ps): t=g.evaluate('([p,o])=>show(p,o)',[q,o]); g.wait_for_timeout(100); f=out.replace('%','%02d'%i); g.screenshot(path=f,type='jpeg',quality=93,timeout=120000); print(q,'%.0f ms'%t,f)
    b.close()

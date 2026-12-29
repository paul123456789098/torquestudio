# places between two pictures in the wide film: t_mvd.py "shot:frame,…" cols width -> r/z.jpg
import sys,http.server,threading,os,glob
from playwright.sync_api import sync_playwright
from PIL import Image,ImageDraw
os.chdir('/home/claude/f/site')
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),Q); threading.Thread(target=srv.serve_forever,daemon=True).start(); port=srv.server_address[1]
L=sys.argv[1].split(','); c,w=int(sys.argv[2]),int(sys.argv[3]); d_=float(sys.argv[4]) if len(sys.argv)>4 else .4
for f in glob.glob('/home/claude/f/r/e_*.jpg'): os.remove(f)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); g=b.new_page(viewport={'width':1512,'height':827},device_scale_factor=d_); g.goto(f'http://127.0.0.1:{port}/dev.html'); g.wait_for_function('document.documentElement.dataset.ready',timeout=60000); g.wait_for_timeout(2000); g.evaluate('info.free=1')
    for i,x in enumerate(L):
        n,k=x.split(':'); v=g.evaluate('([s,k])=>F.vhOf(s,k)',[n,float(k)]); g.evaluate('v=>go(v,900)',v)
        for _ in range(60):
            if g.evaluate('(()=>{const p=F.where(S.y/(innerHeight/100)),q=F.pair(p);return R.has(q.i)&&R.has(q.j)})()'): break
            g.wait_for_timeout(200)
        g.wait_for_timeout(900); g.screenshot(path='/home/claude/f/r/e_%02d.jpg'%i,type='jpeg',quality=88)
    b.close()
fs=sorted(glob.glob('/home/claude/f/r/e_*.jpg')); h=round(w*827/1512); rows=-(-len(fs)//c); o=Image.new('RGB',(c*(w+4),rows*(h+14)),'white'); d=ImageDraw.Draw(o)
for i,f in enumerate(fs): x,y=(i%c)*(w+4),(i//c)*(h+14); o.paste(Image.open(f).resize((w,h),Image.LANCZOS),(x,y+12)); d.text((x+2,y),L[i],fill='black')
o.save('/home/claude/f/r/z.jpg',quality=90); print(o.size,len(fs))

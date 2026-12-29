# a thumb on the glass: flicks through the whole page, the film must never jump, never run against the thumb, and must stop only where it should
import sys,http.server,threading,os,json
from playwright.sync_api import sync_playwright
os.chdir('/home/claude/f/site')
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),Q); threading.Thread(target=srv.serve_forever,daemon=True).start(); port=srv.server_address[1]
D=float(sys.argv[1]) if len(sys.argv)>1 else 260; N=int(sys.argv[2]) if len(sys.argv)>2 else 12; Y0=float(sys.argv[3]) if len(sys.argv)>3 else 0
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); c=b.new_context(viewport={'width':390,'height':844},device_scale_factor=.5,has_touch=True,is_mobile=True); g=c.new_page(); g.on('console',lambda m:print('·',m.text[:300]) if 'Driver Message' not in m.text and 'favicon' not in m.text else None); g.on('pageerror',lambda e:print('!',e)); g.goto(f'http://127.0.0.1:{port}/dev_pt.html'); g.wait_for_function('document.documentElement.dataset.ready',timeout=60000); g.wait_for_function('document.documentElement.classList.contains("on")',timeout=60000)
    print(g.evaluate("[matchMedia('(pointer:coarse)').matches,innerWidth,innerHeight]"))
    cdp=c.new_cdp_session(g); g.evaluate('''()=>{window.lg=[];const nm=p=>{const q=F.pair(p),s=R.F[q.i].s;return s.name+':'+(p-F.place(s.name,0)).toFixed(2)};window.nm=nm;let la=-1;(function f(){if(info.at!==undefined&&info.at!==la){la=info.at;lg.push([Math.round(performance.now()),+info.at.toFixed(3),Math.round(scrollY)])}requestAnimationFrame(f)})()}''')
    if Y0: g.evaluate('v=>scrollTo(0,v*8.44)',Y0); g.wait_for_timeout(4000)
    for i in range(N):
        a=g.evaluate('info.at'); y=g.evaluate('scrollY'); g.evaluate('lg.length=0')
        y0=640 if D>0 else 240; cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':195,'y':y0}]}); n=14
        for k in range(1,n+1): cdp.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':195,'y':y0-D*k/n}]}); g.wait_for_timeout(12)
        cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]})
        for _ in range(60):
            g.wait_for_timeout(200); q=g.evaluate('[info.at,performance.now()-(lg.length?lg[lg.length-1][0]:0)]')
            if q[1]>900: break
        L=g.evaluate('lg'); z=g.evaluate('[info.at,scrollY,nm(info.at)]'); s=1 if D>0 else -1; dl=[(y_[1]-x_[1])*s for x_,y_ in zip(L,L[1:])]; dt=[max(1,y_[0]-x_[0]) for x_,y_ in zip(L,L[1:])]
        print(i,'y %d>%d'%(y,z[1]),z[2],'film %.1f>%.1f'%(a,z[0]),'back %.2f'%min(dl+[0]),'step max %.2f'%max(dl+[0]),'speed max %.0f f/s'%max([d/t*1000 for d,t in zip(dl,dt) if t>10]+[0]),'n',len(L),'time %.1f s'%((L[-1][0]-L[0][0])/1000 if L else 0),'prof',[round(q_,1) for q_ in ([ (L[j+max(1,len(L)//12)][1]-L[j][1])/max(1,len(L)//12) for j in range(0,len(L)-max(1,len(L)//12),max(1,len(L)//12))] if len(L)>12 else [])])
    b.close()

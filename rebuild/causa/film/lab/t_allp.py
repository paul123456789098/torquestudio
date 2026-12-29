# everything a finger can do in the finished file for phones: t_allp.py file [w h]   STEPS=a,b
import sys,time,os,json
from playwright.sync_api import sync_playwright
f=os.path.abspath(sys.argv[1]); w,h=(int(sys.argv[2]),int(sys.argv[3])) if len(sys.argv)>3 else (390,844); bad=[]; out=[]; P=json.load(open('/home/claude/f/places.json')); only=os.environ.get('STEPS'); only=only.split(',') if only else None
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); c=b.new_context(viewport={'width':w,'height':h},device_scale_factor=1,is_mobile=True,has_touch=True); g=c.new_page(); d=c.new_cdp_session(g)
    g.on('console',lambda m:bad.append(('console',m.type,m.text[:200])) if m.type in('error','warning') and 'Driver Message' not in m.text and 'GPU stall' not in m.text else None); g.on('pageerror',lambda e:bad.append(('error',str(e)[:300]))); g.on('request',lambda r:out.append(r.url[:120]) if not r.url.startswith(('file:','data:','blob:')) else None)
    t=time.time(); g.goto('file://'+f,wait_until='commit'); g.wait_for_function('document.documentElement.classList.contains("on")',timeout=120000); print('first picture %.1f s'%(time.time()-t)); vh=h/100
    print('height vh %.0f'%(g.evaluate('document.documentElement.scrollHeight')/vh),'overflow x',g.evaluate('document.documentElement.scrollWidth-innerWidth'))
    ev=lambda s,*a:g.evaluate(s,*a); wt=g.wait_for_timeout
    def go(v,ms=3000): ev('y=>scrollTo({top:y,behavior:"instant"})',v*vh); wt(ms)
    def touch(t,pts): d.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':[{'x':x,'y':y} for x,y in pts]})
    def drag(x0,y0,x1,y1,n=12,hold=0):
        touch('touchStart',[(x0,y0)])
        for i in range(1,n+1): touch('touchMove',[(x0+(x1-x0)*i/n,y0+(y1-y0)*i/n)]); wt(30)
        r=ev('document.documentElement.className'); wt(hold); touch('touchEnd',[]); return r
    def box(s): return ev('s=>{const e=document.querySelector(s);if(!e)return null;const r=e.getBoundingClientRect();return [getComputedStyle(e).visibility,Math.round(r.left),Math.round(r.top),Math.round(r.right),Math.round(r.bottom)]}',s)
    def tap(s):
        q=box(s)
        if not q or q[0]!='visible': return ('hidden',q)
        g.touchscreen.tap((q[1]+q[3])/2,(q[2]+q[4])/2); wt(900); return 'ok'
    def step(n,fn):
        if only and n not in only: return
        t0=time.time()
        try: r=fn()
        except Exception as e: r='FAIL '+str(e)[:200]; bad.append((n,r))
        print(n,r,'%.0f s'%(time.time()-t0),flush=True)
    def swipe():
        go(0); y0=ev('scrollY'); drag(200,600,200,300); wt(900); return ev('scrollY')-y0
    def disc():
        go(0); r=drag(195,370,330,372,14,600); wt(1500); return r,'scroll',ev('scrollY')
    def menu():
        go(0,800); a=tap('#menu'); q=ev('document.documentElement.className'); s=box('#sheet'); g.screenshot(path='/home/claude/f/r/ph_menu.jpg',type='jpeg'); t2=tap('#shut'); q2=ev('document.documentElement.className'); tap('#menu'); tap('#sheet li:first-child a'); wt(2500); return a,q,s,t2,q2,'product ->',round(ev('scrollY')/vh)
    def video(): go(0,800); r=tap('.hero .btn--g'); wt(2500); return r,round(ev('scrollY')/vh),box('#video')
    def screen():
        go(P['avenue:36.6']+1); a=[tap('#explain'),ev('document.querySelector("#why").hidden'),tap('#explain'),tap('#approve'),ev('[document.querySelector("#ui").dataset.state,document.querySelector("#cap30").textContent]'),tap('#undo'),ev('document.querySelector("#ui").dataset.state')]; return a,box('#ui')
    def automate(): go(P['domino:22']); return box('#autoCap'),ev('document.querySelector("#handled").textContent')
    def negotiate(): go(P['Z.bowl'][0]+60,2500); a=ev('document.querySelector("#dealP").textContent'); r=drag(200,480,90,470,14,900); q=ev('document.querySelector("#dealP").textContent'); go(P['Z.bowl'][1]-6,3500); return a,r,q,ev('[...document.querySelectorAll("#dealT,#dealP,#dealE,#dealS,#dealD")].map(e=>e.textContent).join(" | ")'),box('#negCap'),box('#talkB')
    def day():
        go(P['sun:59']-30,3500); a=[box('#steerCap'),tap('[data-day="0"]')]; wt(5000); a+=[ev('document.querySelector("#sSave").textContent'),tap('[data-day="1"]')]; wt(6000); a+=[ev('document.querySelector("#floor").textContent'),ev('[...document.querySelectorAll("[data-day]")].map(b=>b.getAttribute("aria-pressed")).join()'),box('#sayYou'),box('#sayAg')]; return a
    def systems(): go(P['gates:12']); a=box('#sysCap'); r=tap('#cats button:nth-child(5)'); return a,r,ev('document.querySelector("#catList").textContent.slice(0,60)')
    def sand(): go(P['sand:16']); return box('#n86'),box('#n16'),box('#n11'),box('#quote')
    def faq():
        go(P['dusk:93'],3500); a=box('#faqs'); r=[]
        for i in range(2,6): r.append(tap('.q:nth-child(%d) button'%i)); r.append(ev('[...document.querySelectorAll(".q")].findIndex(q=>q.classList.contains("on"))')); r.append(box('#faqs')[4])
        return a,r
    def three(): o=[]; [ (go(P['dusk:%d'%k],2600),o.append(box('.who:nth-of-type(%d)'%i))) for i,k in ((1,29),(2,37),(3,45)) ]; return o
    def press(): o=[]; [ (go(P['dusk:%d'%k],2600),o.append(ev('i=>{const r=document.querySelectorAll(".press")[i].getBoundingClientRect();return [Math.round(r.left),Math.round(r.top),Math.round(r.right),Math.round(r.bottom)]}',i))) for i,k in enumerate((59,65,71,77,83)) ]; return o
    def end(): ev('scrollTo(0,1e9)'); wt(5000); a=[box('.paid'),box('#cta'),box('.foot')]; r=drag(195,400,300,402,12,500); g.screenshot(path='/home/claude/f/r/ph_end.jpg',type='jpeg'); return a,r
    def fast():
        for v in list(range(0,3700,230))+list(range(3700,0,-310)): ev('y=>scrollTo({top:y,behavior:"instant"})',v*vh); wt(70)
        wt(2500); return ev('scrollY')
    def turn(): go(P['dusk:37']); a=ev('scrollY/innerHeight'); g.set_viewport_size({'width':412,'height':760}); wt(2500); q=ev('scrollY/innerHeight'); g.set_viewport_size({'width':w,'height':h}); wt(2000); return round(a,2),round(q,2),round(ev('scrollY/innerHeight'),2)
    for n in ('swipe','disc','menu','video','screen','automate','negotiate','day','systems','sand','three','press','faq','end','fast','turn'): step(n,locals()[n])
    b.close()
print('bad',bad[:10],len(bad)); print('outside',sorted(set(out))[:10])

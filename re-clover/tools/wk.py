# wk.py prefix url w h scale s1 s2 ... : the page in WebKit (the Safari engine), real pixels grabbed from a virtual screen
# run with: /usr/bin/python3.12 tools/wk.py ...
import os,sys,subprocess,time,json
out,url,w,h,sc=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]); pts=sys.argv[6:]
D=':%d'%(90+os.getpid()%400); xv=subprocess.Popen(['Xvfb',D,'-screen','0',f'{w*sc+20}x{h*sc+20}x24','+extension','GLX'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1.2)
os.environ.update(DISPLAY=D,GDK_SCALE=str(sc),LIBGL_ALWAYS_SOFTWARE='1',GALLIUM_DRIVER='llvmpipe',WEBKIT_DISABLE_DMABUF_RENDERER='1',NO_AT_BRIDGE='1',GDK_BACKEND='x11')
import gi
gi.require_version('Gtk','3.0'); gi.require_version('WebKit2','4.1')
from gi.repository import Gtk,WebKit2,GLib
win=Gtk.Window(); win.set_default_size(w,h); win.set_decorated(False); win.move(0,0)
v=WebKit2.WebView(); s=v.get_settings(); s.set_enable_webgl(True); s.set_enable_write_console_messages_to_stdout(True); s.set_enable_developer_extras(True); s.set_hardware_acceleration_policy(WebKit2.HardwareAccelerationPolicy.ALWAYS)
s.set_user_agent('Mozilla/5.0 (iPhone; CPU iPhone OS 18_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.5 Mobile/15E148 Safari/604.1'); v.set_size_request(w,h); win.add(v); win.show_all()
t0=time.time()
def js(code,cb):
    def done(o,r):
        try: x=o.evaluate_javascript_finish(r); cb(x.to_string())
        except Exception as e: cb('JSERR '+str(e))
    v.evaluate_javascript(code,-1,None,None,None,done)
def stop(*a): Gtk.main_quit()
i=[0]
def grab(n): subprocess.run(['ffmpeg','-y','-loglevel','error','-f','x11grab','-draw_mouse','0','-video_size',f'{w*sc}x{h*sc}','-i',D+'.0+0,0','-frames:v','1','-q:v','2',f'{out}{n}.jpg'])
def nxt():
    if i[0]>=len(pts): return stop()
    p=pts[i[0]]; k,_,f=p.replace('+-','-').replace('-','+-').partition('+')
    pos=f"(()=>{{const S=__sec();return Math.max(0,Math.min(S.max,Math.round({'S.max' if p=='max' else p if p[0].isdigit() else f'S.sec.{k}.t+({f or 0})*S.VH'})))}})()"
    def shot(r):
        print(p,r,round(time.time()-t0,1),flush=True)
        def g(): grab(i[0]); i[0]+=1; nxt(); return False
        GLib.timeout_add(900,g)
    js(f"(()=>{{const y={pos};scrollTo(0,y);const r=__draw(y,1);return JSON.stringify([y,r,innerWidth,innerHeight,devicePixelRatio,document.documentElement.scrollWidth])}})()",shot)
LIVE=os.environ.get('LIVE')
def nxtL():
    if i[0]>=len(pts): return stop()
    p=pts[i[0]]; k,_,f=p.replace('+-','-').replace('-','+-').partition('+')
    pos='document.documentElement.scrollHeight-innerHeight' if p=='max' else p if p[0].isdigit() else f"document.querySelector('#{k}').getBoundingClientRect().top+scrollY+({f or 0})*innerHeight"
    def after(r):
        def g(): js("(()=>{const r=document.querySelector('#gl').getBoundingClientRect(),l=window.__live?__live():{};return JSON.stringify([Math.round(scrollY),r.top,r.height,l.acc,l.raf,document.documentElement.className])})()",lambda q:(print(p,q,flush=True),grab(i[0]),i.__setitem__(0,i[0]+1),nxtL())); return False
        GLib.timeout_add(int(os.environ.get('WAIT','3500')),g)
    js(f"scrollTo(0,Math.round({pos}));1",after)
def poll():
    if LIVE:
        if time.time()-t0>float(LIVE): nxtL(); return False
        return True
    if time.time()-t0>float(os.environ.get('WKT','200')): print('timeout'); js("JSON.stringify([document.title,document.documentElement.className])",lambda r:(print(r),grab('T'),stop())); return False
    if v.get_title()=='ready': print('ready',round(time.time()-t0,1),flush=True); nxt(); return False
    return True
v.connect('load-failed',lambda *a:(print('load failed',a[3].message),stop())); v.connect('web-process-terminated',lambda *a:(print('web process died',a[1]),stop()))
GLib.timeout_add(500,poll); v.load_uri(url); Gtk.main(); xv.terminate()

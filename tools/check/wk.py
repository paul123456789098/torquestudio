# wk.py name url W H pos… : the page in WebKit (the engine of Safari), software graphics
import os; ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); TMP=os.environ.get('OUT',ROOT+'/out'); os.makedirs(TMP,exist_ok=True)
import subprocess, time, json, urllib.request, sys, base64, os, signal
P=4455
def rq(m,path,body=None,t=600):
    r=urllib.request.Request(f'http://127.0.0.1:{P}{path}',method=m,data=None if body is None else json.dumps(body).encode(),headers={'Content-Type':'application/json'})
    try: return json.loads(urllib.request.urlopen(r,timeout=t).read())['value']
    except urllib.error.HTTPError as e: return {'error':e.read().decode()[:600]}
def main(name,url,W,H,ys,rest=0):
    env=dict(os.environ,LIBGL_ALWAYS_SOFTWARE='1',GDK_BACKEND='x11',WEBKIT_DISABLE_COMPOSITING_MODE='0',NO_AT_BRIDGE='1'); env.pop('HTTPS_PROXY',None); env.pop('https_proxy',None)
    d=subprocess.Popen(['xvfb-run','-a','-s','-screen 0 1700x1300x24 +extension GLX','/usr/bin/WebKitWebDriver',f'--port={P}','--host=127.0.0.1'],env=env,stdout=open(TMP+'/wk.log','w'),stderr=subprocess.STDOUT,preexec_fn=os.setsid); time.sleep(3)
    try:
        s=rq('POST','/session',{'capabilities':{'alwaysMatch':{'webkitgtk:browserOptions':{'binary':'/usr/lib/x86_64-linux-gnu/webkit2gtk-4.1/MiniBrowser','args':['--automation']}}}}); print(json.dumps(s)[:300]); S='/session/'+s['sessionId']
        rq('POST',S+'/timeouts',{'script':900000,'pageLoad':600000}); rq('POST',S+'/window/rect',{'width':W,'height':H+60}); 
        ex=lambda js,*a: rq('POST',S+'/execute/async',{'script':js,'args':list(a)},900)
        print(rq('POST',S+'/url',{'url':url})); r=ex("const d=arguments[arguments.length-1];(async()=>{try{await app.boot}catch(e){return 'boot '+e}const g=app.G&&app.G.gl;return {cls:document.documentElement.className,vh:innerHeight,vw:innerWidth,dpr:devicePixelRatio,marks:app.marks,ua:navigator.userAgent,ls:'letterSpacing' in CanvasRenderingContext2D.prototype,rr:'roundRect' in CanvasRenderingContext2D.prototype,oc:typeof OffscreenCanvas,gl:g&&g.getParameter(g.VERSION),max:g&&g.getParameter(g.MAX_TEXTURE_SIZE),fl:g&&!!g.getExtension('EXT_color_buffer_float'),err:window.__err}})().then(d,e=>d('E '+e))"); print(json.dumps(r)[:1500])
        for i,y in enumerate(ys):
            r=ex("const d=arguments[arguments.length-1],y=arguments[0],n=arguments[1];(async()=>{scrollTo(0,y*app.L.vh);for(let i=0;i<8;i++)app.flow.live(.5,scrollY,0);const t=performance.now();app.frame(0);for(let i=1;i<=n;i++)app.frame(i);const g=app.G.gl;g.readPixels(0,0,1,1,g.RGBA,g.UNSIGNED_BYTE,new Uint8Array(4));await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));return [scrollY,Math.round(performance.now()-t),g.getError()]})().then(d,e=>d('E '+e+' '+(e&&e.stack)))",y,rest); print(y,json.dumps(r)[:500]); b=rq('GET',S+'/screenshot'); open(TMP+f'/{name}{i}.png','wb').write(base64.b64decode(b)) if isinstance(b,str) else print(b)
        rq('DELETE',S)
    finally: os.killpg(os.getpgid(d.pid),signal.SIGTERM)
a=sys.argv; main(a[1],a[2],int(a[3]),int(a[4]),[float(x) for x in a[5:]])

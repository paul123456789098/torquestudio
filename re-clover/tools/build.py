# python3 build.py [--release] [out.html]
import re,base64,subprocess,sys,os,json,math
S='/home/claude/w2/site/'; MD='/home/claude/w2/media/'; rel='--release' in sys.argv
def dolly():
    t=json.load(open('/home/claude/film/todo/20_dolly.json')); F=sorted(t['frames']); o=[]
    for n,a in F:
        C=[float(a['cx']),float(a['cy']),float(a['ch'])]; L=[float(a['lx']),float(a['ly']),float(a['lz'])]; P=(6.1,-1.3,6.5); z=[C[i]-L[i] for i in range(3)]; m=math.sqrt(sum(q*q for q in z)); z=[q/m for q in z]; x=[-z[1],z[0],0]; m=math.hypot(*x[:2]); x=[q/m for q in x]; y=[z[1]*x[2]-z[2]*x[1],z[2]*x[0]-z[0]*x[2],z[0]*x[1]-z[1]*x[0]]; d=[P[i]-C[i] for i in range(3)]; dz=-sum(d[i]*z[i] for i in range(3)); f=55/36; o.append([round(.5+f*sum(d[i]*x[i] for i in range(3))/dz,6),round(.5-f*sum(d[i]*y[i] for i in range(3))/dz*t['w']/t['h'],6),round(10/dz,6)])
    return o
def sun():
    t=json.load(open('/home/claude/film/todo/20_dolly.json')); o=[]; az,el=math.radians(9),math.radians(7.5); D=(math.sin(az)*math.cos(el),math.cos(az)*math.cos(el),math.sin(el)); f=55/36
    for n,a in sorted(t['frames']):
        C=[float(a['cx']),float(a['cy']),float(a['ch'])]; L=[float(a['lx']),float(a['ly']),float(a['lz'])]; z=[C[i]-L[i] for i in range(3)]; m=math.sqrt(sum(q*q for q in z)); z=[q/m for q in z]; x=[-z[1],z[0],0]; m=math.hypot(*x[:2]); x=[q/m for q in x]; y=[z[1]*x[2]-z[2]*x[1],z[2]*x[0]-z[0]*x[2],z[0]*x[1]-z[1]*x[0]]; dz=-sum(D[i]*z[i] for i in range(3)); o.append([round(.5+f*sum(D[i]*x[i] for i in range(3))/dz,4),round(.5-f*sum(D[i]*y[i] for i in range(3))/dz*t['w']/t['h'],4)])
    return o
def soft(q,qf):
    # what is out of focus has no edge: its depth is spread as wide as the lens spreads the thing itself
    import numpy as np
    from scipy import ndimage as nd
    # the slits between the four leaves go with the leaves: the sun in them would otherwise be cut by the coarse map
    m=np.abs(q-qf)<.22*qf; yy,xx=np.mgrid[-6:7,-6:7]; m=np.pad(m,8); cl=nd.binary_closing(m,yy**2+xx**2<=38)[8:-8,8:-8]&~m[8:-8,8:-8]&(q<qf*.7); q=np.where(cl,qf,q)
    e=[0,.05,.12,.20,.30,.42,.56,.74,1.01]; out=nd.gaussian_filter(np.where(q<.05,q,0),1.); 
    for a,b in zip(e[1:-1],e[2:]):
        m=((q>=a)&(q<b)).astype(np.float32)
        if not m.any(): continue
        c=min(9.,max(.0,(a+b)/2-qf)*15); d=nd.maximum_filter(m,int(2*round(.8+c*.6)+1)); s=.7+c*.55; w=nd.gaussian_filter(m*1.,s+1.2); v=nd.gaussian_filter(q*m,s+1.2)/np.maximum(w,1e-4); al=np.clip(nd.gaussian_filter(d,s),0,1); far=w<2e-3; v=np.where(far,(a+b)/2,v); out=out*(1-al)+np.clip(v,a,b)*al
    return out
def depths(ids):
    import zlib,numpy as np
    from scipy import ndimage as nd
    z=np.load('/home/claude/film/data/zd.npz')['z'][ids]; q=np.clip(10/z/1.25,0,1); al=np.array(meta['dolly']['al'])[ids][:,2]/1.25; q=np.stack([soft(nd.maximum_filter(a,3),f) for a,f in zip(q,al)]); np.save('/tmp/zsoft.npy',q); b=(q*255+.5).astype(np.uint8); d=np.diff(b.astype(np.int16),axis=2,prepend=0).astype(np.uint8); open(MD+'dollyz.bin','wb').write(zlib.compress(d.tobytes(),9)); return [b.shape[2],b.shape[1],b.shape[0]]
meta={f[:-5]:json.load(open(MD+f)) for f in sorted(os.listdir(MD)) if f.endswith('.json')}
if 'dolly' in meta: meta['dolly']['al']=dolly(); meta['dolly']['sn']=sun(); meta['dolly']['cam']=[[float(a[k]) for k in ('cx','cy','ch','lx','ly','lz')] for n,a in sorted(json.load(open('/home/claude/film/todo/20_dolly.json'))['frames'])]; meta['dolly']['z']=depths(meta['dolly']['ids'])
wall=json.load(open('/home/claude/film/fin/wall2.json'))
open(S+'src/meta.gen.js','w').write('export const META='+json.dumps(meta,separators=(',',':'))+';\n')
r=subprocess.run([S+'node_modules/.bin/esbuild',S+'src/main.js','--bundle','--format=iife','--target=chrome110','--charset=utf8','--define:__WALL__='+json.dumps(wall,separators=(',',':')),'--define:__DEV__='+('false' if rel else 'true'),'--define:__PERF__='+('true' if '--perf' in sys.argv else 'false')]+(['--minify'] if rel else []),capture_output=True,text=True)
if r.returncode: print(r.stderr[:3000]); sys.exit(1)
js=r.stdout; css=open(S+'style.css').read(); font=base64.b64encode(open(S+'fonts/node_modules/@fontsource-variable/host-grotesk/files/host-grotesk-latin-wght-normal.woff2','rb').read()).decode(); css=css.replace('/*FONT*/','data:font/woff2;base64,'+font); css=css.replace('/*PRINTS*/',''.join('.ph%d{background-image:url(data:image/webp;base64,%s)}'%(i,base64.b64encode(open(MD+'p%d.webp'%i,'rb').read()).decode()) for i in range(5))); logo=open(S+'logo.svgpart').read(); po=MD+'poster.webp'
h=open(S+'page.html').read().replace('/*POSTER*/','data:image/webp;base64,'+base64.b64encode(open(po,'rb').read()).decode() if os.path.exists(po) else '').replace('/*CSS*/',css).replace('<!--LOGO-->',logo)
if rel:
    parts=[f'<script type="text/plain" id="a:{f}">'+base64.b64encode(open(MD+f,'rb').read()).decode()+'</script>' for f in sorted(os.listdir(MD)) if f.endswith(('.av1','.bin')) or ('_' in f and f.endswith('.webp'))]
    h=h.replace('<script>/*JS*/</script>','\n'.join(parts)+'\n<script>/*JS*/</script>')
h=h.replace('/*JS*/',js.replace('</script','<\\/script')); out=sys.argv[-1] if sys.argv[-1].endswith('.html') else S+'index.html'; open(out,'w').write(h); print(out,len(h)//1024,'KB')

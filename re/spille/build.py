# one self-contained page: every asset packed into one base64 block
import os,re,json,base64,subprocess,io,sys,zlib,glob
from PIL import Image
import numpy as np
OUT=sys.argv[1] if len(sys.argv)>1 else 'dist/spillehallen.html'; os.makedirs('dist',exist_ok=True); os.makedirs('gen/w',exist_ok=True)
def webp(src,dst,q=None,lossless=False,near=100,mode=None):
    if os.path.exists(dst) and os.path.getmtime(dst)>os.path.getmtime(src): return
    im=Image.open(src); im=im.convert(mode) if mode else im
    if lossless: im.save(dst,'WEBP',lossless=True,quality=100,method=6,exact=True)
    else: im.save(dst,'WEBP',quality=q,method=6,exact=True,alpha_quality=100)
A={}   # name used in the code -> file
for n in ('gen/env_day.png','gen/env_night.png'): d='gen/w/'+os.path.basename(n)[:-4]+'.webp'; webp(n,d,lossless=True); A[n]=d
for n,q in (('tex/glaze.png',None),('tex/teak.png',90),('tex/smudge.png',86),('tex/brush.png',90),('tex/gobo.png',92),('tex/leaves.png',90)):
    d='gen/w/'+os.path.basename(n)[:-4]+'.webp'; webp(n,d,q=q,lossless=q is None); A[n]=d
for n in sorted(glob.glob('out/*_ao.png')): d='gen/w/'+os.path.basename(n)[:-4]+'.webp'; webp(n,d,q=88,mode='RGB'); A[n]=d
for n in sorted(glob.glob('out/*_wall.png')): d='gen/w/'+os.path.basename(n)[:-4]+'.webp'; webp(n,d,q=90,mode='RGB'); A[n]=d
sd=json.load(open('gen/sdf.json'))
for k in sd: n=f'gen/sdf_{k}.png'; d=f'gen/w/sdf_{k}.webp'; webp(n,d,lossless=True); A[n]=d
webp('gen/pcb.png','gen/w/pcb.webp',q=90,mode='RGB'); A['gen/pcb.png']='gen/w/pcb.webp'
for m in ('machine','lbox','inside','col','counter','phone','switch'): A[f'gen/m/{m}.json']=f'gen/m/{m}.json'; A[f'gen/m/{m}.bin']=f'gen/m/{m}.bin'
for f in ('gen/env_day_night.json','gen/sdf.json','gen/main.json','gen/games.json','gen/hall.json','gen/main_art.svg','gen/main_ids.svg','gen/reels.svg'): A[f]=f
for f in sorted(glob.glob('gen/pl/*.svg'))+sorted(glob.glob('gen/ic/*.webp'))+sorted(glob.glob('snd/*.mp3')): A[f]=f
for m in ('base','m1','m2'): A[f'gen/hall_{m}.webp']=f'gen/hall_{m}.webp'
blob=b''; idx={}; T={}
for n,f in A.items():
    b=open(f,'rb').read()
    z=0
    if f.endswith(('.svg','.json')): c=zlib.compressobj(9,zlib.DEFLATED,-15); b=c.compress(b)+c.flush(); z=1
    idx[n]=[len(blob),len(b)]+([1] if z else []); blob+=b; k=f.split('/')[-1].split('_')[0]; T[f]=len(b)
big=sorted(T.items(),key=lambda x:-x[1])[:14]; print('assets',len(A),'files',round(len(blob)/1e6,2),'MB'); print('  '+', '.join(f'{k.split("/")[-1]} {v//1024}K' for k,v in big))
def font(w):
    o=f'gen/w/a{w}.woff2'
    if not os.path.exists(o): subprocess.run(['pyftsubset',f'fonts/albert-{w}.ttf','--unicodes=U+0020-007E,U+00A0-00FF,U+2013,U+2014,U+2018-201D,U+2022,U+2026,U+2002','--flavor=woff2',f'--output-file={o}','--layout-features=*'],check=True)
    return base64.b64encode(open(o,'rb').read()).decode()
subprocess.run(['npx','esbuild','src/app.js','--bundle','--minify','--outfile=gen/app.min.js','--format=iife','--log-level=error','--legal-comments=none'],check=True)
js=open('gen/app.min.js').read().replace('</script','<\\/script')
subprocess.run(['python3','mk.py'],check=True); h=open('t_app.html').read()
f=''.join(f'@font-face{{font-family:"Albert Sans";src:url(data:font/woff2;base64,{font(w)}) format("woff2");font-weight:{w};font-display:block}}' for w in (500,600,700,800,900))
h=re.sub(r'(@font-face\{[^}]*\})+',lambda m:f,h,1); h=h.replace('<script src="gen/app.js"></script>','<script>window.__IDX='+json.dumps(idx,separators=(',',':'))+'</script>\n<script type="text/plain" id="pk">'+base64.b64encode(blob).decode()+'</script>\n<script>'+js+'</script>')
open(OUT,'w').write(h); print(OUT,round(os.path.getsize(OUT)/1e6,2),'MB','js',len(js)//1024,'K')

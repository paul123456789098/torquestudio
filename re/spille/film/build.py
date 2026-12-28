# one self-contained page: every picture of the film travels inside it as text
import os,re,json,base64,subprocess,glob,sys
os.chdir('/home/claude/work/film'); OUT=sys.argv[1] if len(sys.argv)>1 else 'dist/spillehallen.html'; os.makedirs('dist',exist_ok=True)
F=sorted(f for f in os.listdir('pk') if f.endswith(('.avif','.svg','.png','.mp3','.webp'))); idx={n:i for i,n in enumerate(F)}
subprocess.run(['python3','mk.py'],check=True); h=open('t_app.html').read()
subprocess.run(['../sp/node_modules/.bin/esbuild','src/app.js','--bundle','--minify','--format=iife','--outfile=gen/app.min.js','--log-level=error','--legal-comments=none'],check=True); js=open('gen/app.min.js').read().replace('</script','<\\/script')
f=''.join(f'@font-face{{font-family:"Albert Sans";src:url(data:font/woff2;base64,{base64.b64encode(open(f"../sp/gen/w/a{w}.woff2","rb").read()).decode()}) format("woff2");font-weight:{w};font-display:block}}' for w in (500,600,700,800,900))
h=re.sub(r'(@font-face\{[^}]*\})+',lambda m:f,h,count=1)
pk='\n'.join(f'<script type="text/plain" id="pk-{i}">{base64.b64encode(open("pk/"+n,"rb").read()).decode()}</script>' for n,i in idx.items())
h=h.replace('<script src="gen/app.js"></script>','<script>window.__PK='+json.dumps(idx,separators=(',',':'))+'</script>\n'+pk+'\n<script>'+js+'</script>'); open(OUT,'w').write(h)
b=sum(os.path.getsize('pk/'+n) for n in F); print(OUT,round(os.path.getsize(OUT)/1e6,2),'MB; pictures',len(F),round(b/1e6,2),'MB; js',len(js)//1024,'K')

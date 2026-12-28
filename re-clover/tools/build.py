import re,base64,subprocess,sys,os
S='/home/claude/w/site/'; rel='--release' in sys.argv
r=subprocess.run([S+'node_modules/.bin/esbuild',S+'src/main.js','--bundle','--format=iife','--target=chrome110','--charset=utf8']+(['--minify'] if rel else []),capture_output=True,text=True); 
if r.returncode: print(r.stderr[:3000]); sys.exit(1)
js=r.stdout; css=open(S+'style.css').read(); font=base64.b64encode(open(S+'fonts/node_modules/@fontsource-variable/host-grotesk/files/host-grotesk-latin-wght-normal.woff2','rb').read()).decode()
css=css.replace('/*FONT*/','data:font/woff2;base64,'+font); old=open('/home/claude/w/old/body.html').read(); logo=re.search(r'<symbol id="lg".*?</symbol>',old,re.S).group(0)
h=open(S+'page.html').read().replace('/*HERO*/','data:image/webp;base64,'+base64.b64encode(open(S+'hero.webp','rb').read()).decode()).replace('/*CSS*/',css).replace('<!--LOGO-->',logo)
if rel:
    used=sorted(f for f in os.listdir('/home/claude/w/pk') if f.endswith(('.bin','.avif','.webp'))); parts=[]
    for f in used: parts.append(f'<script type="text/plain" id="a:{f}">'+base64.b64encode(open('/home/claude/w/pk/'+f,'rb').read()).decode()+'</script>')
    h=h.replace('<script>/*JS*/</script>','\n'.join(parts)+'\n<script>/*JS*/</script>')
h=h.replace('/*JS*/',js.replace('</script','<\\/script')); out=sys.argv[-1] if sys.argv[-1].endswith('.html') else S+'index.html'; open(out,'w').write(h); print(out,len(h)//1024,'KB')

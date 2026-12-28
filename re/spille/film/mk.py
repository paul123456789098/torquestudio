# index.html for the dev server from the parts
import re,json,os
os.chdir('/home/claude/work/film'); s=open('index.src.html').read(); sec=open('sections.html').read(); lg=open('../sp/logo_src.svg').read(); lg=re.sub(r'<\?xml.*?\?>','',lg)
ids=re.findall(r'<section id="([\w-]+)"',sec); s=s.replace('<!--SECTIONS-->',sec).replace('<!--ANCHORS-->',''.join(f'<i id="a-{i}"></i>' for i in ids)).replace('<!--LOGO-->',re.sub(r'<svg [^>]*?viewBox="([^"]+)"[^>]*>',r'<svg viewBox="\1" width="112" height="41" aria-hidden="true">',lg))
f=''.join(f'@font-face{{font-family:"Albert Sans";src:url(/fonts/albert-{w}.ttf);font-weight:{w};font-display:block}}' for w in (500,600,700,800,900)); s=s.replace('/*FONTS*/',f)
m=json.load(open('pk/meta.json')); m['games']=json.load(open('gen/games.json')); m['cells']=[l[4] for l in json.load(open('gen/main.json'))['lamps']]
if __name__=='__main__': s=s.replace('<!--DATA-->','<script>'+('window.__ml=62;' if os.path.exists('pk/OLDLENS') else '')+'window.__META='+json.dumps(m)+'</script>'); open('t_app.html','w').write(s); print('t_app.html',len(s))

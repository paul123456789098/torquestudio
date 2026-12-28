# index.html for the dev server from the parts
import re
s=open('index.src.html').read(); sec=open('sections.html').read(); lg=open('logo_src.svg').read(); lg=re.sub(r'<\?xml.*?\?>','',lg)
ids=re.findall(r'<section id="([\w-]+)"',sec); s=s.replace('<!--SECTIONS-->',sec).replace('<!--ANCHORS-->',''.join(f'<i id="a-{i}"></i>' for i in ids)).replace('<!--LOGO-->',re.sub(r'<svg [^>]*?viewBox="([^"]+)"[^>]*>',r'<svg viewBox="\1" width="118" height="40" aria-hidden="true">',lg))
f=''.join(f'@font-face{{font-family:"Albert Sans";src:url(fonts/albert-{w}.ttf);font-weight:{w};font-display:block}}' for w in (500,600,700,800,900)); s=s.replace('/*FONTS*/',f).replace('<!--DATA-->',''); open('t_app.html','w').write(s)

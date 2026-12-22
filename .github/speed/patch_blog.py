#!/usr/bin/env python3
"""Speed edits for the light pages: /blog/, every article, the two Spain pages, /legal and /privacy.

    python3 .github/speed/patch_blog.py            edits every page that is not edited yet (safe to run again)
    python3 .github/speed/patch_blog.py --check    changes nothing: says whether every page has every edit and every picture exists

Run on a clean main it gives the same files as the branch. Run it again after adding an article made from an old copy of the template:
all articles get exactly the same blocks. Smaller picture copies come from blog_images.js (run it first).

What and why
 1 glow    the two circles behind the page (blur 90px) and the three in the closing call (blur 18px) become plain gradients of the same look.
           Chrome blurs the first two once, into layers 40% bigger than needed, and the three small ones in every frame; Safari blurs all of
           them in every frame. (A small stretched canvas was tried and dropped: 45% more work for a browser without a video card.)
 2 scroll  the reading progress read the position of every heading in every scroll frame, right after writing styles: a forced
           layout of the whole article each time, and one more while the page was still loading. Positions are now read once per layout.
 3 off     the ring and the liquid of the closing call kept moving off screen: now paused there.
 4 fonts   the stylesheet with ten @font-face rules held back the first paint for one more round trip: the same rules are inside
           the page now, and the files the page really uses are asked for at once (no second layout when they arrive).
           Until they do, Arial with the same widths stands in, so that titles do not jump from five lines to four.
           Changed fonts/fonts.css? Change FACES here too.
 5 images  srcset + sizes. `sizes` follows the real layout and is never smaller than it: checked for every width from 320 to 2560 px and every
           usual pixel density, the chosen copy always has at least as many pixels as the screen shows.
 6 next    links to other articles are fetched ahead when the cursor rests on them (speculation rules, html only).
"""
import re, sys, os, json
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
CHECK = '--check' in sys.argv
problems = []

# ---------------------------------------------------------------- 4 fonts
LATIN = 'U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD'
EXT = 'U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF'
FACES = '\n'.join("@font-face{font-family:'%s';font-style:normal;font-display:swap;font-weight:%d;src:url(/fonts/%s-%s-%d-normal.woff2) format('woff2');unicode-range:%s}"
                  % (fam, w, slug, sub, w, rng)
                  for fam, slug, weights in (('Space Grotesk', 'space-grotesk', (400, 500, 600)), ('Inter', 'inter', (400, 500)))
                  for w in weights for sub, rng in (('latin-ext', EXT), ('latin', LATIN)))
# Arial stretched to the widths of the real fonts: stands in only until they arrive, so lines break in the same places and nothing jumps.
# Its characters are only those that the real fonts have, so it never shows once they are here.
NEAR = '\n'.join("@font-face{font-family:'%s near';font-weight:%d;src:local('Arial'),local('ArialMT'),local('Liberation Sans');size-adjust:%s%%;ascent-override:%s%%;descent-override:%s%%;line-gap-override:0%%;unicode-range:U+20-7E,U+A1-AC,U+AE-FF,U+2013-2014,U+2018-2019,U+201C-201D,U+2026,U+20AC}" % x
                 for x in (('Inter', 400, 106.9, 90.62, 22.56), ('Inter', 500, 107.98, 89.72, 22.34), ('Space Grotesk', 400, 109.32, 90.01, 26.71), ('Space Grotesk', 500, 109.04, 90.24, 26.78)))
PRELOAD = lambda files: ''.join('<link rel="preload" href="/fonts/%s-normal.woff2" as="font" type="font/woff2" crossorigin>' % f for f in files)
THREE = ('inter-latin-400', 'inter-latin-500', 'space-grotesk-latin-500'); FOUR = THREE + ('space-grotesk-latin-400',)   # what each page really uses
FONTS = '\n<style>/* same rules as /fonts/fonts.css, here so that the first paint does not wait for one more file */\n' + FACES + '\n' + NEAR + '</style>'

# ---------------------------------------------------------------- 1 glow
GLOW = r'''<script>/* Soft glows. A blurred circle is still round, so its blur can be worked out once and written down as a plain radial gradient:
   the same picture without the blur filter, which is the most expensive thing on this page to draw. Without this script the css blur stays.
   edge: where the shape ends, as a share of the box; sig: the blur in px; disc: a filled circle, otherwise a fade from the middle to the edge */
window.TQ_GLOW=function(el,edge,sig,rgb,disc){
  var w=el.offsetWidth; if(!w||el.tqW===w) return; el.tqW=w;
  function I(x){ var t=x/3.75; /* exp(-x) times the Bessel function I0 */
    if(t<1){ t*=t; return Math.exp(-x)*(1+t*(3.5156229+t*(3.0899424+t*(1.2067492+t*(.2659732+t*(.0360768+t*.0045813)))))); }
    t=1/t; return (.39894228+t*(.01328592+t*(.00225319+t*(-.00157565+t*(.00916281+t*(-.02057706+t*(.02635537+t*(-.01647633+t*.00392377))))))))/Math.sqrt(x); }
  var c=el.firstElementChild||el.appendChild(document.createElement('span')), R=w*edge, out=(disc?3:2.4)*sig, v=2*sig*sig, p=[];
  for(var i=0;i<=32;i++){ var r=(R+out)*i/32, a=0;
    for(var j=0;j<48;j++){ var s=R*(j+.5)/48; a+=(disc?1:1-s/R)*s*Math.exp(-(r-s)*(r-s)/v)*I(2*r*s/v); }
    p.push('rgba('+rgb+','+(i<32?a*R/48/sig/sig:0).toFixed(4)+')'); }
  var at='calc('+(50-edge*100)+'% - '+out+'px)', size='calc('+edge*200+'% + '+2*out+'px)';
  c.style.cssText='position:absolute;left:'+at+';top:'+at+';width:'+size+';height:'+size+';background:radial-gradient(closest-side,'+p.join()+')';
  el.style.background=el.style.filter='none';
};
(function(){ var g=document.querySelectorAll('.ap-bg i'), t=0;
  function f(){ t=0; TQ_GLOW(g[0],.62*Math.SQRT1_2,90,'198,99,32'); TQ_GLOW(g[1],.64*Math.SQRT1_2,90,'122,31,43'); }
  f(); addEventListener('resize',function(){ if(!t) t=requestAnimationFrame(f); });
})();</script>'''
BG = '<div class="ap-bg" aria-hidden="true"><i class="g1"></i><i class="g2"></i></div>'

# ---------------------------------------------------------------- 2 scroll, 3 off
SCROLL_OLD = '''last=-1,t=0;
function f(){t=0;var max=root.scrollHeight-innerHeight,k=max>0?scrollY/max:0,p=Math.round(k*100);ring.style.strokeDashoffset=(138.2*(1-k)).toFixed(1);if(p!==last){last=p;pct.textContent=p+'%';}
var id=null;for(var i=0;i<heads.length;i++){if(heads[i].getBoundingClientRect().top<innerHeight*.35)id=heads[i].id;}
items.forEach(function(li){li.classList.toggle('on',li.firstChild.getAttribute('data-to')===id);});}
addEventListener('scroll',function(){if(!t)t=requestAnimationFrame(f);},{passive:true});f();
'''
SCROLL_NEW = '''last=-1,t=0,all=0,tops=[],cur=null,dash='';
/* heights and heading positions are read once per layout (fonts, pictures, an opened answer, the window), never while scrolling */
function m(){var y=scrollY;all=root.scrollHeight;tops=heads.map(function(h){return h.getBoundingClientRect().top+y;});f();}
function f(){t=0;var y=scrollY,vh=innerHeight,max=all-vh,k=max>0?y/max:0,p=Math.round(k*100),o=(138.2*(1-k)).toFixed(1);if(o!==dash)ring.style.strokeDashoffset=dash=o;if(p!==last){last=p;pct.textContent=p+'%';}
var id=null;for(var i=0;i<heads.length;i++){if(tops[i]-y<vh*.35)id=heads[i].id;}
if(id!==cur){cur=id;items.forEach(function(li){li.classList.toggle('on',li.firstChild.getAttribute('data-to')===id);});}}
addEventListener('scroll',function(){if(!t)t=requestAnimationFrame(f);},{passive:true});new ResizeObserver(m).observe(d.body);
/* the ring and the liquid of the closing call move only while they are on screen (or almost) */
var call=d.querySelector('.rd-cta'),drops=call?call.querySelectorAll('.rd-orb i'):[],seen=0;
function liquid(){TQ_GLOW(drops[0],.5,18,'255,122,31',1);TQ_GLOW(drops[1],.5,18,'168,51,26',1);TQ_GLOW(drops[2],.5,18,'255,196,106',1);}
if(call){new IntersectionObserver(function(es){var on=es[es.length-1].isIntersecting;call.classList.toggle('off',!on);if(on&&!seen&&drops.length===3){seen=1;liquid();addEventListener('resize',liquid);}},{rootMargin:'300px 0px'}).observe(call);}
'''
# the turning part of the ring is a conic gradient: it looks the same at any size, and must only cover the box when turned (its diagonal).
# 220-240% made layers of up to 2700x2700 px.
RING = '@media(min-width:881px){.rd-cta .plaque-ring b{width:160%}.bk .plaque-ring b{width:130%}}\n'
CSS_OLD = '.rd-orb .o3{width:70%;height:70%;left:12%;bottom:-18%;background:#ffc46a;opacity:.8;animation:orb3 8s ease-in-out infinite}\n'
CSS_NEW = CSS_OLD + '.rd-cta.off .plaque-ring b,.rd-cta.off .rd-orb i{animation-play-state:paused}.rd-ring span{contain:layout size}\n' + RING

# ---------------------------------------------------------------- 5 images
def srcset(name, widths, full):
    return ', '.join('/%s-%d.webp %dw' % (name, w, w) for w in widths) + ', /%s.webp %dw' % (name, full)
SIZES = dict(
    cover='(max-width:880px) calc(100vw - 34px), (max-width:1280px) 42.5vw, (max-width:1580px) 540px, 533px',
    big='(max-width:880px) calc(100vw - 58px), (max-width:1180px) 44vw, 517px',
    row='(max-width:880px) 92px, 150px',
    rel='(max-width:572px) calc(100vw - 92px), (max-width:1280px) 342px, 240px',
    inline='(max-width:880px) calc(100vw - 74px), 720px')
WIDTHS = dict(cover=(640, 800, 1200), big=(640, 800, 1200), row=(320, 640), rel=(320, 640, 800, 1200), inline=(800, 1200))
def attrs(name, kind): return ' srcset="%s" sizes="%s"' % (srcset(name, WIDTHS[kind], 1600), SIZES[kind])
IMAGES = (  # markup before the picture, picture name, kind
    (r'<figure class="rd-cover">', 'card', 'cover'), (r'<div class="bk-media">', 'card', 'big'), (r'<span class="bk-row-img">', 'card', 'row'),
    (r'<a class="rd-rel-c" href="[^"]*">', 'card', 'rel'), (r'<figure class="rd-fig">', 'inline', 'inline'))
def images(s):
    for before, part, kind in IMAGES:
        s = re.sub(r'(%s<img src="/(blog-a\d+-%s)\.webp")(?! srcset)' % (before, part), lambda m: m.group(1) + attrs(m.group(2), kind), s)
    # a 1200x800 copy is not exactly 1600:1067, so the text below would move by a fraction of a pixel: the original's shape is written down
    s = re.sub(r'(<figure class="rd-fig"><img [^>]*?) width="(\d+)" height="(\d+)"(?! style)', r'\1 width="\2" height="\3" style="aspect-ratio:\2/\3"', s)
    # the newest article's cover is the largest thing on the first screen of /blog/: asked for first, not lazily
    s = re.sub(r'(<div class="bk-media"><img [^>]*?) loading="lazy" decoding="async">', r'\1 fetchpriority="high">', s)
    # article a07: the banner picture (75 KB) in a copy that fits
    s = s.replace('<img src="/lamplight/img/g-gold-alley.776cdd62.webp" alt="" width="960"',
                  '<img src="/lamplight/img/g-gold-alley.776cdd62.webp" srcset="/blog-a07-gold-alley-640.webp 640w, /lamplight/img/g-gold-alley.776cdd62.webp 960w" sizes="(max-width:700px) calc(92vw - 67px), (max-width:880px) 324px, 285px" alt="" width="960"')
    return s
# article a07: the three banners are laid out only when they come near the screen. Their size does not depend on what is inside, so nothing moves,
# and their three extra fonts (56 KB) no longer load together with the first screen. From then on they are ordinary boxes again.
LGV_OLD = '.lgv{margin:2.2em 0 0!important'
LGV_NEW = '.lgv-b{content-visibility:auto}' + LGV_OLD
LGV_JS = '''<script>document.querySelectorAll('.lgv-b').forEach(function(b){b.addEventListener('contentvisibilityautostatechange',function(e){if(!e.skipped)b.style.contentVisibility='visible';});});</script>'''
def banners(s, f):
    if 'class="lgv"' not in s or LGV_JS in s: return s
    s = once(s, LGV_OLD, LGV_NEW, 'banner styles', f); i = s.index('</figure>', s.index('class="lgv"')) + len('</figure>')
    return s[:i] + LGV_JS + s[i:]

# ---------------------------------------------------------------- apply
def once(s, old, new, what, f):
    if new in s: return s
    n = s.count(old)
    if n != 1: problems.append('%s: %s found %d times, must be 1' % (f, what, n)); return s
    return s.replace(old, new)
def run(f, edits):
    p = os.path.join(ROOT, f); s0 = s = open(p, encoding='utf-8', newline='').read()
    for e in edits: s = e(s, f)
    for name in set(re.findall(r'/((?:blog-a|lamplight/img/)[\w./-]+?\.(?:webp|jpg))', s)):
        if not os.path.exists(os.path.join(ROOT, name)): problems.append('%s: picture %s does not exist (run blog_images.js)' % (f, name))
    if s != s0:
        if CHECK: problems.append(f + ': not edited yet')
        else: open(p, 'w', encoding='utf-8', newline='').write(s); print('edited', f)
fonts = lambda href, files, note='': lambda s, f: once(s, '<link rel="stylesheet" href="%s">' % href, note + PRELOAD(files) + FONTS, 'font stylesheet', f)
def near(s, f):
    s = once(s, '--serif:"Space Grotesk","Inter",system-ui,sans-serif', '--serif:"Space Grotesk","Space Grotesk near","Inter",system-ui,sans-serif', 'heading font', f)
    return once(s, '--sans:"Inter",system-ui,-apple-system,sans-serif', '--sans:"Inter","Inter near",system-ui,-apple-system,sans-serif', 'text font', f)
# 6 next page: when the cursor rests on a link to another article (or a finger goes down on it), the browser may fetch that page ahead.
# Only the html, nothing in it runs until the click, so visits are counted as before. Browsers without the feature ignore the block.
NEXT = '<script type="speculationrules">{"prefetch":[{"where":{"href_matches":"/blog/*"},"eagerness":"moderate"}]}</script>\n'
def ahead(s, f): return s if NEXT in s else once(s, '</body></html>', NEXT + '</body></html>', 'end of page', f)
NOTE = '<!-- new article: node .github/speed/blog_images.js makes the smaller copies of its pictures, python3 .github/speed/patch_blog.py --check checks the page -->\n'
glow = lambda s, f: once(s, BG, BG + '\n' + GLOW, 'background glows', f)
imgs = lambda s, f: images(s)
article = lambda s, f: once(s, SCROLL_OLD, SCROLL_NEW, 'scroll handler', f)
styles = lambda s, f: once(s, CSS_OLD, CSS_NEW, 'orb styles', f)

arts = sorted('blog/' + x for x in os.listdir(os.path.join(ROOT, 'blog')) if x.endswith('.html') and x != 'index.html')
for f in arts: run(f, [fonts('/fonts/fonts.css', FOUR, NOTE), near, styles, glow, article, imgs, banners, ahead])
run('blog/index.html', [fonts('/fonts/fonts.css', THREE, NOTE), near, styles, glow, imgs, ahead])
for f in ('design-subscription-spain.html', 'es/suscripcion-diseno-espana.html'): run(f, [fonts('/fonts/fonts.css', FOUR), near, glow])
for f in ('legal.html', 'privacy.html'): run(f, [fonts('fonts/fonts.css', THREE), near])
# the same article bodies for the reader on the home page: pictures only, nothing else in the file changes
esc = lambda s: json.dumps(s, ensure_ascii=False)[1:-1]
def bodies(s, f):
    for a in json.loads(s).values():
        for asc in (False, True):
            old = json.dumps(a['body'], ensure_ascii=asc)[1:-1]
            if s.count(old) == 1: s = s.replace(old, json.dumps(images(a['body']), ensure_ascii=asc)[1:-1]); break
        else: problems.append(f + ': an article body was not found as written')
    return s
run('blog/articles.json', [bodies])
print('\n'.join(problems) if problems else 'all pages have all edits, all pictures exist'); sys.exit(1 if problems else 0)

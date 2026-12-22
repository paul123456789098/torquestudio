#!/usr/bin/env python3
"""Speed edits for the light pages: /blog/, every article, the two Spain pages, /legal and /privacy.

    python3 .github/speed/patch_blog.py            edits every page that is not edited yet (safe to run again)
    python3 .github/speed/patch_blog.py --check    changes nothing: says whether every page has every edit and every picture exists

Run on a clean main it gives the same files as the branch. Run it again after adding an article made from an old copy of the template:
all articles get exactly the same blocks. Smaller picture copies come from blog_images.js (run it first).

What and why
 1 glow    the two circles behind the page (blur 90px) and the three in the closing call (blur 18px) become plain gradients of the same look.
           Chrome blurs the first two once, into layers 35-40% bigger than needed, and the three small ones again in every frame. (Safari is
           not measured; it is known to apply such a filter while composing each frame. A small stretched canvas was tried and dropped: 45%
           more work where there is no video card.)
 2 scroll  the reading progress read the position of every heading in every scroll frame, right after writing styles: a forced
           layout of the whole article each time, and one more while the page was still loading. Positions are now read once per layout.
 3 ring    the ring and the liquid of the closing call kept moving off screen: now paused there. The turning part of the ring was a layer of
           220-240% of the box width: now exactly its diagonal, which is all that can ever be seen.
 4 fonts   the stylesheet with ten @font-face rules held back the first paint for one more round trip: the same rules are inside
           the page now, and the files the page really uses are asked for at once (no second layout when they arrive).
           Until they do, Arial with the same widths stands in, so that titles do not jump from five lines to four.
           Changed fonts/fonts.css? Change FACES here too.
 5 images  srcset + sizes. `sizes` follows the real layout and is never smaller than it: checked for every width from 320 to 2560 px and every
           usual pixel density, the chosen copy always has at least as many pixels as the screen shows.
 6 next    links to other articles are fetched ahead when the cursor rests on them (speculation rules, html only).
 7 css     every page carried the styles of the whole site (31-34 KB): the rules that cannot match anything here are gone.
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
   Each item: element, where its shape ends as a share of its box, blur in px, colour, 1 for a filled circle (else a fade from the middle to the edge) */
window.TQ_GLOW=function(list){
  function I(x){ var t=x/3.75; /* exp(-x) times the Bessel function I0 */
    if(t<1){ t*=t; return Math.exp(-x)*(1+t*(3.5156229+t*(3.0899424+t*(1.2067492+t*(.2659732+t*(.0360768+t*.0045813)))))); }
    t=1/t; return (.39894228+t*(.01328592+t*(.00225319+t*(-.00157565+t*(.00916281+t*(-.02057706+t*(.02635537+t*(-.01647633+t*.00392377))))))))/Math.sqrt(x); }
  list.map(function(q){ return q[0].offsetWidth; }).forEach(function(w,n){ /* all sizes are read before anything is written */
    var q=list[n], el=q[0], edge=q[1], sig=q[2], disc=q[4]; if(!w||el.tqW===w) return; el.tqW=w;
    var c=el.firstElementChild||el.appendChild(document.createElement('span')), R=w*edge, out=(disc?3:2.4)*sig, v=2*sig*sig, p=[];
    for(var i=0;i<=32;i++){ var r=(R+out)*i/32, lo=Math.max(0,r-4*sig), h=(Math.min(R,r+4*sig)-lo)/12, a=0;
      for(var j=0;j<=12;j++){ var s=lo+h*j; a+=(j%12?j%2?4:2:1)*(disc?1:1-s/R)*s*Math.exp(-(r-s)*(r-s)/v)*I(2*r*s/v); } /* Simpson's rule */
      p.push('rgba('+q[3]+','+(i<32?a*h/3/sig/sig:0).toFixed(4)+')'); }
    var at='calc('+(50-edge*100)+'% - '+out+'px)', size='calc('+edge*200+'% + '+2*out+'px)';
    c.style.cssText='position:absolute;left:'+at+';top:'+at+';width:'+size+';height:'+size+';background:radial-gradient(closest-side,'+p.join()+')';
    el.style.background=el.style.filter='none';
  });
};
(function(){ var g=document.querySelectorAll('.ap-bg i'), t=0;
  function f(){ t=0; TQ_GLOW([[g[0],.62*Math.SQRT1_2,90,'198,99,32'],[g[1],.64*Math.SQRT1_2,90,'122,31,43']]); }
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
/* very old browsers have no ResizeObserver: there the places are read after loading and when the window changes */
var RO=window.ResizeObserver||function(fn){this.observe=function(){fn();addEventListener('load',fn);addEventListener('resize',fn);};};
addEventListener('scroll',function(){if(!t)t=requestAnimationFrame(f);},{passive:true});new RO(m).observe(d.body);
/* the ring and the liquid of the closing call move only while they are on screen (or almost) */
var call=d.querySelector('.rd-cta'),drops=call?call.querySelectorAll('.rd-orb i'):[],seen=0;
function liquid(){TQ_GLOW([[drops[0],.5,18,'255,122,31',1],[drops[1],.5,18,'168,51,26',1],[drops[2],.5,18,'255,196,106',1]]);}
/* the turning part of its ring is a conic gradient, it looks the same at any size: the diagonal of the box is enough (it was 220% of the width) */
var turn=call&&call.querySelector('.plaque-ring b');
if(turn){new RO(function(){turn.style.width=matchMedia('(max-width:880px)').matches?'':Math.ceil(Math.hypot(call.offsetWidth,call.offsetHeight))+2+'px';}).observe(call);}
if(call){new IntersectionObserver(function(es){var on=es[es.length-1].isIntersecting;call.classList.toggle('off',!on);if(on&&!seen&&drops.length===3){seen=1;liquid();addEventListener('resize',liquid);}},{rootMargin:'300px 0px'}).observe(call);}
'''
CSS_OLD = '.rd-orb .o3{width:70%;height:70%;left:12%;bottom:-18%;background:#ffc46a;opacity:.8;animation:orb3 8s ease-in-out infinite}\n'
CSS_NEW = CSS_OLD + '.rd-cta.off .plaque-ring b,.rd-cta.off .rd-orb i{animation-play-state:paused}.rd-ring span{contain:layout size}\n'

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
# article a07: the three banners far below bring three fonts of their own (56 KB), which loaded together with the first screen. Until the page has
# loaded they are laid out only if they are near the screen; their size does not depend on what is inside, so nothing moves. Right after that the
# three files are fetched, and when all are here the banners become ordinary boxes again, long before anyone gets there: every font that arrives
# makes the browser lay out the whole article again, so they arrive together.
LGV_OLD = '.lgv{margin:2.2em 0 0!important'
LGV_NEW = '.lgv-b{content-visibility:auto}' + LGV_OLD
LGV_JS = '''<script>addEventListener('load',function(){function show(){document.querySelectorAll('.lgv-b').forEach(function(b){b.style.contentVisibility='visible';});}
Promise.all(['kanit-700','kanit-500','prompt-400'].map(function(n){return fetch('/lamplight/fonts/'+n+'.woff2').then(function(r){return r.arrayBuffer();});})).then(show,show);});</script>'''
def banners(s, f):
    if 'class="lgv"' not in s or LGV_JS in s: return s
    s = once(s, LGV_OLD, LGV_NEW, 'banner styles', f); i = s.index('</figure>', s.index('class="lgv"')) + len('</figure>')
    return s[:i] + LGV_JS + s[i:]

# ---------------------------------------------------------------- 7 css of other pages
# Every page carried the style block of the whole site. A rule goes away only if none of its selectors can match here: each names a class or an id
# that is neither in the markup of the page nor in its scripts. Articles all keep the same block with every rule of the article itself (rd-*, faq,
# buttons, tables), used in this article or not; there only the parts of other pages listed in FOREIGN go. The consent banner (ck) is never touched.
FOREIGN = re.compile(r'^(hero(-.*)?|about-plaque|form|bk(-.*)?|bl-(page|sub)|pr-.*|s-head|rd-open|rd-closing|rd|pv-tag|eyebrow|wrap|glass-soft|blog|main)$')
def names(s):
    s = re.sub(r'<style>.*?</style>|<script type="(?:application/ld\+json|speculationrules)">.*?</script>', '', s, flags=re.S)
    found = set(w for c in re.findall(r'\b(?:class|id)="([^"]*)"', s) for w in c.split())
    for js in re.findall(r'<script>(.*?)</script>', s, re.S): found |= set(re.findall(r'[A-Za-z][\w-]*', js))
    return found
def trim(s, f, article=False):
    m = re.search(r'<style>(\*\{margin:0.*?)</style>', s, re.S); here = names(s)
    def gone(part):
        needs = re.findall(r'[.#]([A-Za-z][\w-]*)', re.sub(r':not\([^)]*\)', '', part))
        return 'ck' not in needs and any(n not in here and (not article or FOREIGN.match(n)) for n in needs)
    def walk(css):
        out, i = [], 0
        while True:
            j = css.find('{', i)
            if j < 0: out.append(css[i:]); return ''.join(out)
            depth, k = 1, j + 1
            while depth: depth += {'{': 1, '}': -1}.get(css[k], 0); k += 1
            chunk, sel = css[i:k], re.sub(r'/\*.*?\*/', '', css[i:j], flags=re.S).strip(); i = k
            if sel.startswith(('@media', '@supports')):
                inner = walk(css[j + 1:k - 1])
                if inner.strip(): out.append(css[k - len(chunk):j + 1] + inner + '}')
            elif sel.startswith('@') or not all(gone(p) for p in re.split(r',(?![^()]*\))', sel)): out.append(chunk)
    css = walk(m.group(1)); rest = css + re.sub(r'<style>\*\{margin:0.*?</style>', '', s, flags=re.S)
    for name in re.findall(r'@keyframes ([\w-]+)', css):
        if not re.search(r'animation(-name)?:[^;}]*\b%s\b' % name, rest): css = re.sub(r'\n?@keyframes %s\{(?:[^{}]*\{[^{}]*\})*\}' % name, '', css)
    return s[:m.start(1)] + css + s[m.end(1):]
trim_page = lambda s, f: trim(s, f)
trim_article = lambda s, f: trim(s, f, True)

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
for f in arts: run(f, [fonts('/fonts/fonts.css', FOUR, NOTE), near, styles, glow, article, imgs, banners, ahead, trim_article])
# /blog/: the same ring around the big card shows up under the cursor
CARD_OLD = "var a=e.target.closest&&e.target.closest('[data-article]');if(a)location.href='/blog/'+a.getAttribute('data-article');});\n"
CARD_NEW = CARD_OLD + '''/* the ring of the big card is seen only under the cursor: it turns while it is seen, until it has faded out. Its turning part is a conic
   gradient, it looks the same at any size: the diagonal of the card is enough. It was 240% of the width, a layer of up to 2700x2700 px
   painted at the moment of the first hover */
(function(){var c=document.querySelector('.bk'),b=c&&c.querySelector('.plaque-ring b'),t;if(!b)return;
if(window.ResizeObserver)new ResizeObserver(function(){b.style.width=Math.ceil(Math.hypot(c.offsetWidth,c.offsetHeight))+2+'px';}).observe(c);
c.addEventListener('pointerenter',function(){clearTimeout(t);c.classList.add('turn');});
c.addEventListener('pointerleave',function(){t=setTimeout(function(){c.classList.remove('turn');},700);});})();
'''
HOVER_OLD = '.bk:hover .plaque-ring{opacity:.9}'
HOVER_NEW = HOVER_OLD + '.bk:not(:hover):not(.turn) .plaque-ring b{animation-play-state:paused}'
card = lambda s, f: once(once(s, CARD_OLD, CARD_NEW, 'card script', f), HOVER_OLD, HOVER_NEW, 'card ring', f)
run('blog/index.html', [card, fonts('/fonts/fonts.css', THREE, NOTE), near, glow, imgs, ahead, trim_page])
for f in ('design-subscription-spain.html', 'es/suscripcion-diseno-espana.html'): run(f, [fonts('/fonts/fonts.css', FOUR), near, glow, trim_page])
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

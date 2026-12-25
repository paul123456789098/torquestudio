#!/usr/bin/env python3
"""Home page: what the video card has to do for every frame (25.12.2026). Run once from the repo root, after all other patches:
     python3 .github/speed/patch_light.py
Measured on the owner's own Mac (M5, 120 Hz), page standing still: 41 frames a second at "Why us", 54 at the steps, 30 at 10000 px; first scroll 19-33.
A constant load of 72% of what the card can do holds 120 there for 45 seconds, so it is the page, not the computer.
  T1  the letter stands still while the page moves (one frame of the letter costs 1-3 ms in metal and stone, 9 in fire, 21 in crystal, 31 in ice; the whole frame has 8.3)
  T2  60 pictures a second at most, also while one material turns into another (that was 120, with two letters at once); crystal and ice 30
  T3  fire, crystal and ice are worked out at 1.5 points per pixel instead of 2 and enlarged with the light of the picture
  W1  cards of "Why us": no live glass behind them (behind them there is only the soft background)
  W2  only the front card's icon plays; the blurred ones wait for their turn"""
import hashlib, os, re, sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')


class File:
    def __init__(self, rel):
        self.rel, self.path = rel, os.path.join(ROOT, rel)
        self.s = open(self.path, encoding='utf-8', newline='').read()

    def rep(self, old, new, tag, count=1):
        n = self.s.count(old)
        assert n == count, f'{self.rel} {tag}: anchor found {n} times'
        self.s = self.s.replace(old, new)

    def save(self):
        open(self.path, 'w', encoding='utf-8', newline='').write(self.s)
        print('  patched', self.rel)


h, a = File('index.html'), File('app.js')

# T1 the letter rests while the page moves (and is not drawn at all once it has faded: __tqCut)
a.rep('!(innerWidth>880&&!Se&&(window.pageYOffset||0)>innerHeight*.62*.58)',
      '!(innerWidth>880&&!Se&&((window.pageYOffset||0)>(window.__tqCut||innerHeight*.62*.58)||performance.now()<(window.__scrollQuiet||0)-70))', 'T1')
# T2 pace
a.rep('||se&&Tn>se||re&&re.busy&&re.busy();if(!Tb&&Tn-(ma.l||0)<15)return;',
      '||se&&Tn>se;if(re&&re.busy&&re.busy())Tb=0;if(!Tb&&Tn-(ma.l||0)<(re&&re.slow&&re.slow()?30:15))return;', 'T2 pace')
a.rep('return{cycle:Ea,render:wa,busy:function(){return ke!=="hold"}}',
      'return{cycle:Ea,render:wa,busy:function(){return ke!=="hold"},slow:function(){return ke==="hold"&&T&&T.material&&/^(crystal|liquid)$/.test(T.material.userData.kind||"")}}', 'T2 slow')
# T3 size of the light picture
a.rep('render:function(L,oe,G,le){a.getDrawingBufferSize(t),(!e', 'render:function(L,oe,G,le){a.getDrawingBufferSize(t),tqSc(t),(!e', 'T3 main')
a.rep('var o=new W;a.getDrawingBufferSize(o),(!b.rt', 'var o=new W;a.getDrawingBufferSize(o),tqSc(o),(!b.rt', 'T3 back')
a.rep('function Wa(){', 'function tqSc(v){var k=innerWidth>880&&a.getPixelRatio()>1.6?1.5/a.getPixelRatio():1;k<1&&v.set(Math.round(v.x*k),Math.round(v.y*k))}function Wa(){', 'T3 scale')

# W1 cards
h.rep('</style>\n</head>', '</style>\n<style id="spd-light">@media(min-width:901px){html .why-slide.glass{-webkit-backdrop-filter:none!important;backdrop-filter:none!important}}</style>\n</head>', 'W1')
# W2 icons
h.rep('window.__vcL.forEach(function(o){if(o.vis&&(any=!0,', 'window.__vcL.forEach(function(o){if(o.vis&&o.i>=0&&innerWidth>900&&(o.sl===void 0&&(o.sl=o.c.closest(".why-slide")),o.sl)&&o.sl.classList.contains("back")){any=!0;o.v.paused||(o.v.pause(),o.v.__lastPlay=0);return}if(o.vis&&(any=!0,', 'W2')

a.save()
ver = hashlib.sha256(a.s.encode()).hexdigest()[:8]
h.s, n = re.subn(r'app\.js\?v=[0-9a-f]+', 'app.js?v=' + ver, h.s)
assert n >= 1
h.save()
print('app.js?v=' + ver)

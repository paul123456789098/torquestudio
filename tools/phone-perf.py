#!/usr/bin/env python3
"""Phone speed patches applied to the BUILT pages (index.html, design-for-igaming/, design-for-saas/).

The sources of these pages are not in this repository, only the built files. Run this script again after
every rebuild, otherwise a rebuild silently removes these patches:

    python3 tools/phone-perf.py

It is idempotent: every patch carries a marker and is skipped when already present.

1. videos  (home)            A video whose card is more than 300 px off screen is paused, and resumed when the card comes
                             back. Before: every icon and bust film that had once started kept decoding at the bottom of
                             the page (7 at once). The cards draw the last frame they got, so nothing visible changes.
2. diag    (all three pages) ?diag in the address shows a panel: device, GPU, frames a second, long tasks, and the real
                             resolution of every 3D canvas (the iGaming and SaaS pages lower it on their own when a phone
                             falls under 26 frames a second). Without ?diag nothing runs.
"""
import pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

VIDEOS = r'''<script>/*tq-perf:videos*/!function(){if(!window.IntersectionObserver)return;var io=new IntersectionObserver(function(es){es.forEach(function(e){var v=e.target.__tqv;if(!v)return;if(e.isIntersecting){if(v.__tqPaused){v.__tqPaused=!1;if(v.paused)try{var p=v.play();p&&p.catch&&p.catch(function(){})}catch(_){}}}else if(!v.paused){v.__tqPaused=!0;try{v.pause()}catch(_){}}})},{rootMargin:"300px 0px"});[].forEach.call(document.querySelectorAll("video"),function(v){var p=v.parentElement;if(!p||p.__tqv)return;p.__tqv=v;io.observe(p)})}();</script>'''

DIAG_EXTRA = r'''window.__diagExtra=function(){var o=[];[].forEach.call(document.querySelectorAll("canvas"),function(c){var w=c.clientWidth;if(!w||!c.width||w<120)return;o.push("canvas "+(c.id||c.className||"").toString().slice(0,18)+": "+c.width+"×"+c.height+" = "+(c.width/w).toFixed(2)+" px per point")});return o};'''



def diag_script():
    panel = (pathlib.Path(__file__).resolve().parent / 'diag-panel.js').read_text(encoding='utf-8')
    return '<script>/*tq-perf:diag*/' + DIAG_EXTRA + panel + '</script>'


def before_body_end(html, snippet, marker):
    if marker in html:
        return html, False
    i = html.rfind('</body>')
    if i < 0:
        sys.exit('no </body>')
    return html[:i] + snippet + html[i:], True


def patch_home():
    p = ROOT / 'index.html'
    h = p.read_text(encoding='utf-8')
    h, a = before_body_end(h, VIDEOS, 'tq-perf:videos')
    h, b = before_body_end(h, diag_script(), 'tq-perf:diag')
    if a or b:
        p.write_text(h, encoding='utf-8')
    print('home: videos', 'added' if a else 'present', '· diag', 'added' if b else 'present')


def patch_niche(folder):
    p = ROOT / folder / 'index.html'
    h = p.read_text(encoding='utf-8')
    h, b = before_body_end(h, diag_script(), 'tq-perf:diag')
    if b:
        p.write_text(h, encoding='utf-8')
    print(f'{folder}: diag', 'added' if b else 'present')


if __name__ == '__main__':
    patch_home()
    patch_niche('design-for-igaming')
    patch_niche('design-for-saas')

#!/usr/bin/env python3
"""Opply and TxODDS on a real Apple M5 at 1920x1080@2: the video card needs about 14 ms a frame, the screen ticks every 8.3 ms, so frames came unevenly (8 and 17 ms mixed, 69-87 a second)
and the card was busy all the time, scrolling included. When a fast screen (90 Hz and up) cannot be kept up with, the scene is now drawn on every second tick: an even 60. A 60 Hz screen, and a card that keeps up, see no change.
Run from the repository root after patch_lp-opply.py and patch_lp-tx.py; running it twice changes nothing."""
PACE = '''/* an even pace: true = skip this tick */
var tqPace=(()=>{let tl=0,td=0,D=[],k=1,m=0;addEventListener("resize",()=>{D=[];k=1});return()=>{let t=document.timeline&&document.timeline.currentTime||performance.now(),d=t-tl;tl=t;if(!(d>0&&d<100)){D=[];td=t;return!1}
if(k===1){D.push(d);if(D.length>=90){let s=D.sort((a,b)=>a-b);m=s[9];m<11&&s[66]>m*1.5&&(k=Math.max(2,Math.round(16.7/m)));D=[]}td=t;return!1}if(t-td<(k-.5)*m)return!0;td=t;return!1}})();
'''
def patch(f, pairs):
    s = open(f, encoding='utf-8').read()
    if 'tqPace' in s: print(f, 'already there'); return
    for a, b in pairs:
        assert s.count(a) == 1, (f, s.count(a), a[:80]); s = s.replace(a, b)
    open(f, 'w', encoding='utf-8').write(s); print(f, 'changed')
patch('lp/site/opply/index.html', [('var CR=i=>{let e=atob(i),t=new Uint8Array', PACE + 'var CR=i=>{let e=atob(i),t=new Uint8Array'), ('mm=i=>{if(!ah)return!1;', 'mm=i=>{if(!ah)return tqPace();')])
patch('lp/site/tx/app.js', [('_=performance.now();wr.ticker.add(()=>{let I=performance.now(),B=Math.min(.05,(I-_)/1e3);', PACE.replace('var tqPace', 'let tqPace') + '_=performance.now();wr.ticker.add(()=>{if(S&&tqPace())return;let I=performance.now(),B=Math.min(.05,(I-_)/1e3);')])

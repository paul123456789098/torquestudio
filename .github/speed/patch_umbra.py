#!/usr/bin/env python3
"""Speed patches for Umbra, /umbra.html (run once on a clean main, from the repo root).

Nothing here changes what is drawn; S6 is the one change of behaviour. What was wrong, by size of the waste, and what each patch does:

SCRUBBED FILMS (the turning shoe of 01, the plate of 05)
  F1 each file holds one key frame at its start, so every seek of the <video> decoded everything from the first frame up to
     the wanted one: up to 145 frames for one picture, again on every step of the scroll. Now the same file is decoded once,
     in order, on its own thread, a little ahead of the scroll; the frames around the current one are kept ready and the page
     only puts a ready picture on a canvas in the video's place. Same file, same frames. A browser without WebCodecs, a page
     opened from disk or any failure gets the plain <video> back, exactly as before.
  F2 the first film was asked for by the last script of the page; now in the head, after the fonts. Its thread and canvas wait
     for the first paint, so they do not compete with the words.
  F3 the poster of 05 (245 KB) stood in for a first frame that is itself 48 KB into its file: it is asked for only when the
     film cannot be decoded.
SCROLL
  S1 every scene was painted anew at least three times per change of scenes: at its first pixel on the screen (with the
     unpacking of its picture inside that frame), when its text layer appeared, and when the text layer was folded back in.
     Now the neighbours of the current scene are painted ahead, just outside the stage, and layers do not come and go.
  S2 darkening a leaving scene repainted it on every frame; now its own layer changes its transparency.
  S3 the progress line changed its width, a layout per scroll frame; now it slides.
  S4 30 style writes per scroll frame, 25 of them with the value already there: only changes are written.
  S5 the "Back" button is removed at once by the Torque bar, but its scroll listener kept measuring the page on every frame.
  S6 on phones the toolbar coming and going re-measured the whole deck in the middle of a scroll: its length and the place in it
     jumped. So did the keyboard at the e-mail field and a pinch. Now the toolbar only changes the height of the stage.
REST
  R1 the frame loop ran 60-120 times a second with nothing to do; now it runs while the scroll is settling.
  R2 the loop of 06 played for more than half of scene 05, hidden behind it, and its tempo was set on every screen refresh
     instead of on every film frame.
  R3 the frosted pane of the title: in Chromium a filter of the backdrop sees nothing from inside a clipped parent, so two
     noise fields, two warps and a 15 px blur were computed for an empty picture. Checked pixel by pixel, switched off there.
LOAD
  L1 the three fonts are asked for by the head of the page, before the layout discovers them.
  L2 pictures and films of the next scene are asked for one and a half screens before it appears (it was a third of a screen
     for scene 02), so they are there when it does.
  L3 the Torque bar walked all elements of the page three times and wrote a property on the root nobody reads.

Every patch is an exact, unique string replacement; the script stops if an anchor is not found exactly once.
"""
import os, sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
PATH = os.path.join(ROOT, 'umbra.html')

FILM = r'''<script>
/* ── FILM ──
   Both scrubbed clips carry a single key frame, at the start: a seek on a <video> decodes everything from there to the wanted
   frame, again on every step of the scroll. Here the file is decoded once, in order, on its own thread, a little ahead of the
   scroll; the frames around the current one are kept ready, and the page only puts a ready picture on a canvas in the video's
   place. No WebCodecs, a page opened from disk, any failure: the page falls back to the plain <video>. */
window.Film=(function(){
  /* the thread. In: {size}, {b:the next piece of the file}..., {end}; {c:wanted frame,d:direction,on:in reach,r:width/height of the place}.
     Out: {n,fps,dur,w,h} once, {i,p:picture,x:its left edge}, {drop:[...]}, {drop:-1,x,w: all, the part of the frame has changed}, {fail} */
  function engine(post){
    var buf=new Uint8Array(0),len=0,                      /* the file, as much of it as has arrived */
        S=[],N=0,fps=0,us=0,W=0,H=0,cfg=null,open=false,  /* frames in decoding order: [offset, size, number on the screen] */
        dec=null,fed=0,came=[],out=-1,run=0,given=0,got=0,conv=0,drained=false, /* next frame to feed, frames out, all of them out up to here, restarts, traffic */
        c=0,dir=1,on=true,ratio=0,crop=null,step=-1,A=0,B=0,lo=0,hi=0,has=[], /* wanted frame; the window A..B to fill, lo..hi to keep; what the page holds */
        win=[],Q=6,bad=0,idle=0,watch=0,seen=-1,still=0,dead=false;
    function fail(m){ if(dead) return; dead=true; clearTimeout(idle); clearTimeout(watch); try{ dec&&dec.close(); }catch(e){} post({fail:String(m&&m.message||m)}); }

    /* the index of the mp4: where each frame lies and in which order they are shown. False until all of it is here */
    function index(){
      var v=new DataView(buf.buffer,0,len),u=function(a){ return v.getUint32(a); };
      function sub(b,name){ for(var a=b[0],s;a+8<=b[1];a+=s){ s=u(a); if(s<8) throw Error('mp4');
        if(String.fromCharCode(buf[a+4],buf[a+5],buf[a+6],buf[a+7])===name) return [a+8,a+s]; } return null; }
      var m=sub([0,len],'moov'); if(!m||m[1]>len) return false;
      var md=sub(sub(m,'trak'),'mdia'),hd=sub(md,'mdhd')[0],st=sub(sub(md,'minf'),'stbl');
      function tab(n){ var x=sub(st,n); return x?x[0]+4:0; }
      var sz=tab('stsz'),tt=tab('stts'),ct=tab('ctts'),sc=tab('stsc'),co=tab('stco'),e=tab('stsd')+4,av=sub([e+86,e+u(e)],'avcC');
      if(!av||!co||buf[hd]) throw Error('mp4');
      var n=u(sz+4),i=0,k,q,r=0,o,t=0,T=[];
      for(k=1;k<=u(co);k++){ while(r+1<u(sc)&&u(sc+4+12*(r+1))<=k) r++;
        for(o=u(co+4*k),q=u(sc+8+12*r);q-->0&&i<n;i++){ var z=u(sz)||u(sz+8+4*i); S.push([o,z,0]); o+=z; } }
      for(k=0,i=0;k<u(tt);k++) for(q=u(tt+4+8*k);q-->0;i++){ T.push([t,i]); t+=u(tt+8+8*k); }
      if(ct) for(k=0,i=0;k<u(ct);k++) for(q=u(ct+4+8*k);q-->0;i++) T[i][0]+=v.getInt32(ct+8+8*k);
      T.sort(function(a,b){ return a[0]-b[0]; }); T.forEach(function(x,j){ S[x[1]][2]=j; });
      W=v.getUint16(e+32); H=v.getUint16(e+34); fps=u(hd+12)/u(tt+8); us=Math.round(1e6/fps);
      var hex=function(a){ return (256+buf[a]).toString(16).slice(1); };
      cfg={codec:'avc1.'+hex(av[0]+1)+hex(av[0]+2)+hex(av[0]+3),description:buf.slice(av[0],av[1]),codedWidth:W,codedHeight:H};
      N=n; return t/u(hd+12);
    }

    function add(b){
      if(len+b.length>buf.length){ var g=new Uint8Array(Math.max(buf.length*2,len+b.length)); g.set(buf.subarray(0,len)); buf=g; }
      buf.set(b,len); len+=b.length; if(N) return feed();
      var d=index(); if(!d) return;
      VideoDecoder.isConfigSupported(cfg).then(function(s){ if(!s.supported) throw Error('codec'); if(dead) return;
        post({n:N,fps:fps,dur:d,w:W,h:H}); open=true; look(); plan(); }).catch(fail);
    }

    /* a tall screen shows only the middle of the frame: only that part is kept, a quarter of the memory. The margin takes the
       toolbar of a phone coming and going without starting over */
    function look(){
      var need=Math.ceil(H*ratio),tall=ratio>0&&need<W*.6,x;
      if(step>=0&&(tall?crop&&need+4<=crop.w&&need*2>=crop.w:!crop)) return;
      x=tall?2*Math.floor((W-need*1.15)/4):0; crop=tall?{x:x,w:W-2*x}:null;
      /* how many frames to have ready ahead and behind, going down and going up, and how many more to keep behind. A whole frame is 3.6 MB,
         the middle of it on a phone 1.3; a phone is also slower to start over, so there every 6th frame stays for good */
      win=tall?[16,8,6,16,4,12]:[10,6,4,12,3,8]; Q=Math.max(Q,tall?8:6); step=tall?6:0;
      has=[]; post({drop:-1,x:x,w:W-2*x});
    }
    function keep(i){ return on&&((i>=lo&&i<=hi)||(step>0?i%step===0:!has[c]&&i<c&&i%12===0)); }   /* catching up after a jump: some of the frames on the way are shown */
    function sweep(){ for(var i=0,d=[];i<N;i++) if(has[i]&&!keep(i)){ has[i]=0; d.push(i); } if(d.length) post({drop:d}); }

    /* which frames should be ready now. Forward the decoder simply goes on; backward it has to start from the key frame again,
       so that is done for a dozen frames at a time, or at rest */
    function plan(rest){
      clearTimeout(idle); if(!open||dead) return;
      A=Math.max(0,c-(rest===true?win[1]+2:dir>0?win[1]:win[3])); B=Math.min(N-1,c+(rest===true?10:dir>0?win[0]:win[2]));
      if(rest===true){ lo=Math.min(lo,A); hi=Math.max(hi,B); } else { lo=A-(dir>0?win[4]:win[5]); hi=B+Q+4; }
      sweep(); if(!on) return free();
      for(var i=A,back=false;i<=B;i++) if(!has[i]&&i<=out&&(rest===true||i===c||((i-c)*dir>0&&Math.abs(i-c)<=12))) back=true;
      if(back) again();
      feed(); if(rest!==true) idle=setTimeout(plan,160,true);
    }
    function again(){ run++; fed=0; came=[]; out=-1; drained=false; }
    function need(){ for(var i=Math.max(A,out+1);i<=B;i++) if(!has[i]) return true; return false; }
    function here(){ return fed<N&&S[fed][0]+S[fed][1]<=len; }

    function feed(){
      if(dead||!open||!on||!need()) return;
      try{
        if(!dec||dec.state==='closed'){ dec=new VideoDecoder({output:frame,error:lost}); dec.configure(cfg); given=got; again(); }
        for(;given-got+conv<Q&&here();fed++,given++) dec.decode(new EncodedVideoChunk({type:fed?'delta':'key',
          timestamp:(run*N+S[fed][2])*us,duration:us,data:buf.subarray(S[fed][0],S[fed][0]+S[fed][1])}));
        if(fed===N&&!drained){ drained=true; (function(r){ dec.flush().then(function(){ if(r===run&&drained) out=N-1; feed(); },function(){}); })(run); }
      }catch(e){ return lost(e); }
      if(!watch) watch=setTimeout(check,120);
    }
    /* some decoders hold back more frames than others before they give the first one: one that has taken everything in and gives
       nothing gets more. Four seconds of silence is a failure */
    function check(){
      watch=0; if(dead||!on||!need()||(!here()&&fed<N)) return;
      if(got!==seen){ seen=got; still=0; } else if(++still>33) return fail('silence'); else if(Q<40&&dec&&!dec.decodeQueueSize) Q+=4;
      feed(); if(!watch) watch=setTimeout(check,120);
    }
    /* out of reach nothing is held, neither frames nor the decoder */
    function free(){ var d=dec; dec=null; again(); given=got; try{ if(d&&d.state!=='closed') d.close(); }catch(e){} }
    /* a tab left in the background may lose its decoder: a new one is made when a frame is wanted again */
    function lost(e){ free(); if(e&&e.name==='QuotaExceededError') return; if(++bad>3) fail(e); else setTimeout(feed,60); }

    function frame(f){
      var k=Math.round(f.timestamp/us),i=k%N,cut=crop; got++; bad=0;
      if((k-i)/N===run) for(came[i]=1;came[out+1];) out++;            /* some browsers have given them out of order */
      if(has[i]||!keep(i)) f.close();
      else { has[i]=1; conv++;
        (cut?createImageBitmap(f,cut.x,0,cut.w,H):createImageBitmap(f)).then(function(p){ f.close(); conv--;
          if(dead||cut!==crop||!has[i]) p.close(); else post({i:i,p:p,x:cut?cut.x:0},[p]);
          feed(); },function(e){ f.close(); conv--; fail(e); }); }
      feed();
    }
    return function(m){
      if(m.size) buf=new Uint8Array(m.size);
      else if(m.b) try{ add(m.b); }catch(e){ fail(e); }
      else if(m.end){ if(!N) fail('mp4'); }
      else { c=m.c; dir=m.d; on=m.on; ratio=m.r; if(open) look(); plan(); }
    };
  }

  /* src: address of the file; file: the answer to its request, if somebody has already made it */
  return function Film(src,file){
    var thread=null,pic=[],n=0,fps=0,dur=0,video=null,cv=null,cx=null,W=0,H=0,shown=-1,from=0,to=0,asked=0,dead='',tap=null,
        u=0,near=true,c=0,dir=1,ratio=innerWidth/innerHeight,sent='',ready=null,failed=null;
    function fail(m){ if(dead) return; dead=String(m&&m.message||m||'film'); if(thread) thread.terminate(); if(tap) tap.cancel().catch(function(){});
      pic.forEach(function(p){ p&&p.p.close(); }); pic=[]; if(cv){ cv.remove(); video.hidden=false; } if(failed) failed(dead); }
    /* the ready frame nearest to the wanted one; the wanted one itself is normally there */
    function draw(){
      asked=0; if(!video||!n) return; var a=-1;
      for(var d=0;d<n&&a<0;d++) a=pic[c-dir*d]?c-dir*d:pic[c+dir*d]?c+dir*d:-1;
      if(a<0||a===shown||(shown>=0&&Math.abs(shown-c)<=Math.abs(a-c))) return;
      if(!cv){ cv=document.createElement('canvas'); cv.width=W; cv.height=H; cv.setAttribute('aria-hidden','true'); cx=cv.getContext('2d',{alpha:false});
        place(); video.hidden=true; video.parentNode.insertBefore(cv,video.nextSibling); }
      from=pic[a].x; to=from+pic[a].p.width; cx.drawImage(pic[a].p,from,0); shown=a;
    }
    /* "cover", worked out here: the browser rounds the size of a video and the edges of a canvas, which put the film a pixel aside */
    function place(){
      var b=video.parentNode,w=b.clientWidth,h=b.clientHeight,k=Math.max(w/W,h/H),z=window.devicePixelRatio||1; if(!w||!h) return;
      cv.style.cssText='position:absolute;left:'+(w-W*k)/2+'px;top:'+(h-H*k)/2+'px;width:'+Math.round(W*k*z)/z+'px;height:'+Math.round(H*k*z)/z+'px';
    }
    function ask(){
      if(n){ var i=Math.min(n-1,Math.floor(u*(dur-0.05)*fps+0.001)); if(i!==c){ dir=i>c?1:-1; c=i; } }
      var k=c+' '+dir+' '+near+' '+ratio; if(k===sent||dead) return; sent=k; thread.postMessage({c:c,d:dir,on:near,r:ratio}); draw();
    }
    try{
      thread=new Worker(URL.createObjectURL(new Blob(['var f=('+engine+')(function(m,t){postMessage(m,t||[])});onmessage=function(e){f(e.data)}'],{type:'text/javascript'})));
      thread.onerror=thread.onmessageerror=function(e){ fail(e.message); };
      thread.onmessage=function(e){ var m=e.data,i;
        if(dead) return m.p&&m.p.close();
        if(m.fail) return fail(m.fail);
        if(m.drop===-1){ pic.forEach(function(p){ p&&p.p.close(); }); pic=[]; if(m.x<from||m.x+m.w>to) shown=-1; return; }   /* a wider part of the frame is wanted than the canvas has */
        if(m.drop) return m.drop.forEach(function(i){ if(pic[i]){ pic[i].p.close(); pic[i]=null; } });
        if(m.n){ n=m.n; fps=m.fps; dur=m.dur; W=m.w; H=m.h; ask(); if(ready) ready(); return; }
        if(pic[m.i]) pic[m.i].p.close(); pic[m.i]=m;
        if(shown!==c&&!asked) asked=requestAnimationFrame(draw); };
      ask();
      (file||fetch(src)).then(function(r){ if(!r.ok) throw Error(r.status); if(dead) return r.body&&r.body.cancel();
        thread.postMessage({size:+r.headers.get('content-length')||1<<20});
        if(!r.body) return r.arrayBuffer().then(function(b){ thread.postMessage({b:new Uint8Array(b)},[b]); });
        tap=r.body.getReader(); return (function next(){ return tap.read().then(function(q){ if(q.done||dead) return;
          thread.postMessage({b:q.value},[q.value.buffer]); return next(); }); })();
      }).then(function(){ tap=null; if(!dead) thread.postMessage({end:1}); }).catch(fail);
    }catch(e){ fail(e); }
    /* put the film in the place of a <video> */
    this.stand=function(el,yes,no){ video=el; ready=yes; failed=no; if(dead) return no(dead); this.fit(); if(n) yes(); };
    /* p: how much of the clip has gone by; reach: is its scene on the screen or about to be */
    this.to=function(p,reach){ u=p; near=reach; ask(); };
    this.fit=function(){ var b=video&&video.parentNode; if(b&&b.clientHeight){ if(cv) place(); ratio=b.clientWidth/b.clientHeight; ask(); } };
  };
})();
</script>
'''
HEAD = '''<script>/* can this browser unpack a film by itself (see FILM below)? If so, the film of the first screen is asked for here, right after the fonts */
window.filmCan=!!(window.VideoDecoder&&window.createImageBitmap&&window.fetch&&window.Worker&&location.protocol!=='file:');
if(filmCan&&!(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches)) (window.heroFile=fetch('pmedia/dd51bd823b51.mp4')).catch(function(){});</script>
'''

P = []          # (what, old, new)
def p(what, old, new): P.append((what, old, new))

# ───────── head: fonts first, then the film
p('L1 fonts from the head', '''<meta name="theme-color" content="#0A0A0B">
''', '''<meta name="theme-color" content="#0A0A0B">
<link rel="preload" as="font" type="font/woff2" href="pmedia/a63b9e030089.woff2" crossorigin>
<link rel="preload" as="font" type="font/woff2" href="pmedia/5501e7051f59.woff2" crossorigin>
<link rel="preload" as="font" type="font/woff2" href="pmedia/70392a5e3aa6.woff2" crossorigin>
''' + HEAD)
p('F1 the film thread', '''<script>
(function(){
  var root = document.documentElement;
''', FILM + '''
<script>
(function(){
  var root = document.documentElement;
''')

# ───────── styles
p('F1 a film canvas is drawn like the video it replaces: 05', '.plate::after{content:"";position:absolute;inset:0;', '''.plate canvas,.herovid canvas{display:block;filter:var(--plate-grade)}
.plate::after{content:"";position:absolute;inset:0;''')
p('S1 S2 layers stay layers', '''html.js .pbar,html.js .hint{display:block}
''', '''/* the text of a scene and the darkness over it are layers for good: moving or fading them repaints nothing under them. Not the text
   of 03: its cards slide by fractions of a pixel and come out softer inside such a layer */
html.js .inner{will-change:transform,opacity}
html.js #s2 .inner{will-change:auto}
html.js .sc .dim,html.js .floormask,html.js .hint{will-change:opacity}
html.js .pbar{width:100%;transform:translate3d(-100%,0,0);will-change:transform}
html.js .pbar,html.js .hint{display:block}
''')
p('R3 a filter that sees nothing', '''<style id="embed-pane-fix">
''', '''<style id="embed-pane-fix">
/* Chromium: from inside a clipped parent the filter of the backdrop gets an empty picture, whatever lies behind. It changed no
   pixel, but two noise fields, two warps and a 15 px blur were computed for it. Other browsers may see through, they keep it */
html.cr .pane{-webkit-backdrop-filter:none!important;backdrop-filter:none!important}
''')

# ───────── 06: the release loop
p('R2 loaded near, played when seen', '''  var runLoaded = false, runRunning = false;

  function runStart(){
    if (reduce || !runvid) return;
    if (!runLoaded){ runLoaded = true; try{ runvid.load(); }catch(e){} }
''', '''  var runLoaded = false, runRunning = false, runAsked = false;

  function runLoad(){
    if (reduce || !runvid || runLoaded) return;
    runLoaded = true; runvid.preload = 'auto'; try{ runvid.load(); }catch(e){}
  }
  function runStart(){
    if (reduce || !runvid) return;
    runLoad();
''')
p('R2 one ramp', 'if (!runRunning){ runRunning = true; requestAnimationFrame(runRamp); }', 'if (!runRunning){ runRunning = true; runNext(); }')
p('R2 the tempo is set once per film frame', '''  function runRamp(){
    if (!runRunning) return;
    requestAnimationFrame(runRamp);
''', '''  function runNext(){                       /* once per frame of the film, not per refresh of the screen */
    if (runAsked) return; runAsked = true;
    if (runvid.requestVideoFrameCallback) runvid.requestVideoFrameCallback(runRamp); else requestAnimationFrame(runRamp);
  }
  function runRamp(){
    runAsked = false;
    if (!runRunning) return;
    runNext();
''')

# ───────── the engine of the deck
p('S4 only changes are written', '''  function setText(el, s){ if(el.textContent !== s) el.textContent = s; }
''', '''  function setText(el, s){ if(el.textContent !== s) el.textContent = s; }
  function put(el, k, v){ var m = el.__put || (el.__put = {}); if(m[k] !== v){ m[k] = v; el.style[k] = v; } }
''')
p('R3 Chromium only', '''  root.className = (root.className ? root.className + ' ' : '') + 'js';
''', '''  root.className = (root.className ? root.className + ' ' : '') + 'js' + (navigator.userAgentData ? ' cr' : '');
''')
p('F1 the film is told the shape of the screen', '''    measureTrack();
  }

  /* ── lateral track''', '''    dpr = window.devicePixelRatio || 1; barW = bar.offsetWidth;
    hero.fit(); plate.fit();
    measureTrack();
  }

  /* ── lateral track''')
p('S3 widths', '''  var vh = 0, cur = 0, painted = NaN, latSpan = 0;
''', '''  var vh = 0, cur = 0, painted = NaN, latSpan = 0, dpr = 1, barW = 0, lastTs = 0, beat = 16.67, loop = 0;
''')
p('F1 the plain video is the way back', '''  /* One scrubber per clip. Each owns''', '''  /* The film thread (see FILM above) draws the clip. Where it cannot, the scrubber below does it on the <video> itself. */
  function Clip(el, src, file){
    var film = null, old = null;
    function plain(){
      film = null; old = new Scrubber(el, src);
      if (el.dataset.poster){ el.poster = el.dataset.poster; el.removeAttribute('data-poster'); }
      old.load(); again();
    }
    this.load = function(){
      if (this.on) return; this.on = true;
      if (!window.filmCan) return plain();
      /* the file is on its way since the head of the page; the thread and the canvas wait for the first paint, so the words come first */
      requestAnimationFrame(function(){ requestAnimationFrame(function(){
        film = new Film(src, file); film.stand(el, again, plain); again();
      }); });
    };
    this.scrubTo = function(u, reach){ if (film) film.to(cl(u), reach); else if (old) old.scrubTo(u); };
    this.fit = function(){ if (film) film.fit(); };
  }

  /* One scrubber per clip. Each owns''')
p('F1 ready', 'function markReady(){ self.ready = true; painted = NaN; }', 'function markReady(){ self.ready = true; again(); }')
p('F1 hero', '''  var hero = new Scrubber(document.getElementById('spin'),
    'pmedia/dd51bd823b51.mp4');
  var plate = new Scrubber(document.getElementById('plateVid'),
    'pmedia/edc031bc9e2a.mp4');
''', '''  var hero = new Clip(document.getElementById('spin'),
    'pmedia/dd51bd823b51.mp4', window.heroFile);
  var plate = new Clip(document.getElementById('plateVid'),
    'pmedia/edc031bc9e2a.mp4');
''')
p('L2 a screen and a half ahead', '''  hero.load();
  var LEAD = 1.2;
''', '''  hero.load();
  /* where a scene shows its first pixel, and how far ahead of that its files are asked for */
  function enter(i){ return i ? starts[i] - SPAN[i-1]*(1-HD[i-1]) : 0; }
  var LEAD = 1.45, plateEl = document.getElementById('plateVid'), warm = false;
''')
p('F3 L2 stills', '''      if (t <= starts[scene] - LEAD) continue;
''', '''      if (t <= enter(scene) - LEAD) continue;
      if (el === plateEl){ deferred.splice(i, 1); continue; }     /* its film brings its own first frame; the poster is for when it cannot */
''')
p('R1 fonts', '''document.fonts.ready.then(function(){ layoutTitle(); measureTrack(); painted = NaN; });''',
  '''document.fonts.ready.then(function(){ layoutTitle(); measureTrack(); again(); });''')
p('R1 track', 'if(w !== latSpan){ latSpan = w; painted = NaN; }', 'if(w !== latSpan){ latSpan = w; again(); }')

p('S1 neighbours are painted ahead', '''      if(eIn<=0 || eOut>=1){ el.style.visibility='hidden'; continue; }
      el.style.visibility='visible';

      if(eIn<1){
        var q = ease(eIn);
        el.style.transform = 'translate3d(0,'+((1-q)*100)+'%,0)';
        dims[i].style.opacity = 0;
        inners[i].style.transform = 'translate3d(0,'+((1-q)*2)+'rem,0)';
        inners[i].style.opacity = cl((q-0.18)/0.5);
      } else if(eOut>0){
        var r = ease(eOut);
        el.style.transform = 'translate3d(0,'+(-r*14)+'%,0)';
        dims[i].style.opacity = r*0.55;
        inners[i].style.transform = 'none'; inners[i].style.opacity = 1;
      } else {
        el.style.transform = 'none';
        dims[i].style.opacity = 0;
        inners[i].style.transform = 'none'; inners[i].style.opacity = 1;
      }
''', '''      /* while one scene holds the stage, its two neighbours stand just outside it, where nothing of them is seen: their layers are
         painted and their pictures unpacked before their first pixel comes in, not in that frame. The rest is hidden */
      if(eIn<=0 || eOut>=1){
        if(hold<0 ? el.__out : warm && Math.abs(i-hold)===1){
          el.__out = true; put(el,'visibility','visible'); put(el,'transform','translate3d(0,'+(eIn<=0?100:-100)+'%,0)');
          /* the text layer is painted here, on whole pixels, and stays as it is; a scene that comes in unprepared keeps the
             browser's own way, or its text would stay on the fractions of a pixel where it was first painted */
          put(inners[i],'transform','none'); put(inners[i],'opacity','1'); put(inners[i],'willChange','');
        } else { el.__out = false; put(el,'visibility','hidden'); put(inners[i],'willChange','auto'); }
        continue;
      }
      el.__out = false; put(el,'visibility','visible');

      if(eIn<1){
        var q = ease(eIn);
        put(el,'transform','translate3d(0,'+((1-q)*100)+'%,0)');
        put(dims[i],'opacity','0');
        put(inners[i],'transform','translate3d(0,'+((1-q)*2)+'rem,0)');
        put(inners[i],'opacity',String(cl((q-0.18)/0.5)));
      } else {
        var r = eOut>0 ? ease(eOut) : 0;
        put(el,'transform', r ? 'translate3d(0,'+(-r*14)+'%,0)' : 'none');
        put(dims[i],'opacity',String(r*0.55));
        put(inners[i],'transform','none'); put(inners[i],'opacity','1');
      }
''')
p('S1 which scene holds the stage alone', '''    for(var i=0;i<N;i++){
      var el = sc[i];
''', '''    /* the scene that has fully arrived and has not begun to leave; -1 while two of them share the stage */
    var hold = -1;
    for(var h=0;h<N;h++) if(t >= starts[h] && (h===N-1 || t <= starts[h] + SPAN[h]*HD[h])) hold = h;

    for(var i=0;i<N;i++){
      var el = sc[i];
''')
p('F1 S4 title', '''    hero.scrubTo(p0);
''', '''    hero.scrubTo(p0, t < starts[1] + 0.6);
''')
p('S4 floormask', '''    floormask.style.opacity = cl((p0 - 0.62) / 0.22).toFixed(3);
''', '''    put(floormask,'opacity',String(+cl((p0 - 0.62) / 0.22).toFixed(3)));
''')
p('S4 title', '''    tDraw.style.strokeDashoffset = (DASH * (1 - ease(kDraw))).toFixed(0);
    tEdge.style.opacity  = kGlass.toFixed(3);
    tGlass.style.fillOpacity = (0.42 * kGlass).toFixed(3);
    glassplate.style.opacity = kGlass.toFixed(3);
''', '''    put(tDraw,'strokeDashoffset',(DASH * (1 - ease(kDraw))).toFixed(0));
    put(tEdge,'opacity',kGlass.toFixed(3));
    put(tGlass,'fillOpacity',(0.42 * kGlass).toFixed(3));
    put(glassplate,'opacity',kGlass.toFixed(3));
''')
p('S4 track', '''    track.style.transform = 'translate3d('+(-x)+'px,0,0)';
    latbar.style.width = (p2*100)+'%';
''', '''    put(track,'transform','translate3d('+(-x)+'px,0,0)');
    put(latbar,'width',(p2*100)+'%');
''')
p('S4 bars', '''      b.style.bottom = ((lo/MAXMM)*100*p3).toFixed(3) + '%';
      b.style.height = (((hi-lo)/MAXMM)*100*p3).toFixed(3) + '%';
''', '''      put(b,'bottom',((lo/MAXMM)*100*p3).toFixed(3) + '%');
      put(b,'height',(((hi-lo)/MAXMM)*100*p3).toFixed(3) + '%');
''')
p('S4 drop', '''        v.style.bottom = (((lo + (hi-lo)/2)/MAXMM)*100*p3).toFixed(3) + '%';
''', '''        put(v,'bottom',(((lo + (hi-lo)/2)/MAXMM)*100*p3).toFixed(3) + '%');
''')
p('S4 values', '''        v.style.bottom = ((hi/MAXMM)*100*p3).toFixed(3) + '%';
''', '''        put(v,'bottom',((hi/MAXMM)*100*p3).toFixed(3) + '%');
''')
p('F1 L2 plate', '''    if (t > starts[4] - LEAD) plate.load();
    plate.scrubTo((t - starts[4]) / (SPAN[4]*HD[4]));
''', '''    if (t > enter(4) - LEAD) plate.load();
    plate.scrubTo((t - starts[4]) / (SPAN[4]*HD[4]), t > enter(4) - 0.6 && t < starts[5] + 0.25);
''')
p('R2 loop only while seen', '''    if (t > starts[5] - LEAD) runStart(); else runStop();
''', '''    if (t > enter(5) - LEAD) runLoad();
    if (t > enter(5) - 0.15 && t < total + TAIL) runStart(); else runStop();
''')
p('S3 progress', '''    bar.style.width = cl(t/LAST)*100+'%';
    hint.style.opacity = t<0.3 ? 0.62*(1-t/0.3) : 0;
''', '''    /* a full-width line slid to the left, its end on a whole device pixel, where the width used to put it */
    put(bar,'transform','translate3d('+(Math.round(cl(t/LAST)*barW*dpr)/dpr-barW)+'px,0,0)');
    put(hint,'opacity',String(t<0.3 ? 0.62*(1-t/0.3) : 0));
''')
p('R1 the loop sleeps', '''  var lastTs = 0;
  function frame(ts){
    /* rescheduled first: one throw anywhere in paint() used to kill the loop
       and weld the deck to whatever was on screen */
    requestAnimationFrame(frame);
    try{
      var dt = lastTs ? Math.min(64, ts - lastTs) : 16.67;
      lastTs = ts;
''', '''  /* the loop runs while the deck is catching up with the scroll and sleeps when it has: wake() on every scroll, again() when
     something else has changed and the same place has to be painted anew */
  function wake(){ if(!loop){ lastTs = 0; loop = requestAnimationFrame(frame); } }
  function again(){ painted = NaN; wake(); }
  function frame(ts){
    /* rescheduled first: one throw anywhere in paint() used to kill the loop
       and weld the deck to whatever was on screen */
    loop = requestAnimationFrame(frame);
    try{
      var dt = lastTs ? Math.min(64, ts - lastTs) : beat;     /* first frame after a sleep: this screen's usual step */
      if(lastTs && dt < 34) beat = dt;
      lastTs = ts;
''')
p('R1 asleep', '''      if(cur !== painted){ paint(cur); painted = cur; }
''', '''      if(cur !== painted){ paint(cur); painted = cur; }
      else if(cur === target){ cancelAnimationFrame(loop); loop = 0; }
''')
p('R1 awake', '''  paint(0); painted = 0;
  requestAnimationFrame(frame);
''', '''  paint(0); painted = 0;
  window.addEventListener('scroll', function(){ warm = true; wake(); }, {passive:true});
  /* nobody has scrolled yet: the second scene is painted ahead once the first screen is complete */
  window.addEventListener('load', function(){ setTimeout(function(){ if(!warm){ warm = true; again(); } }, 1200); });
  wake();
''')
p('R1 a new size may move the place', '''      layoutTitle(); layout(); paint(cur); painted = cur;
''', '''      layoutTitle(); layout(); paint(cur); painted = cur; wake();
''')
p('S6 toolbar and keyboard of a phone', '''  if(window.visualViewport) window.visualViewport.addEventListener('resize', onResize);
''', '''  /* on a phone the visual viewport also changes with the toolbar, the keyboard and a pinch. The deck used to be measured anew each
     time: its length and the place in it jumped, by half a screen in the middle of the page. Now the toolbar only changes the height
     of the stage, the other two change nothing; a new width (rotation) still measures everything */
  var coarse = !!(window.matchMedia && matchMedia('(pointer:coarse)').matches), laidW = window.innerWidth;
  function onBars(){
    var v = window.visualViewport;
    if(!coarse || window.innerWidth !== laidW){ laidW = window.innerWidth; onResize(); return; }
    if(rzQueued || v.scale > 1.01 || Math.abs(v.height - vh) >= 160) return;
    rzQueued = true;
    requestAnimationFrame(function(){
      rzQueued = false;
      stage.style.height = Math.round(v.height) + 'px';
      layoutTitle(); hero.fit(); plate.fit(); paint(cur); painted = cur; wake();
    });
  }
  if(window.visualViewport) window.visualViewport.addEventListener('resize', onBars);
''')

# ───────── the shared blocks at the end of the page
p('S5 a button that is gone does not measure', '''function upd(){ raf=0; var y=scrollY,''', '''function upd(){ raf=0; if(!b.isConnected){ removeEventListener('scroll',ask); return; } var y=scrollY,''')
p('S5 its listener', ''' addEventListener('scroll',function(){ if(!raf) raf=requestAnimationFrame(upd); },{passive:true}); })();</script>''',
  ''' function ask(){ if(!raf) raf=requestAnimationFrame(upd); }
 addEventListener('scroll',ask,{passive:true}); })();</script>''')
p('L3 the bar', '''      var H=b.offsetHeight; document.documentElement.style.setProperty('--tqc-h',H+'px');
      var all=document.body.querySelectorAll('*');
''', '''      var H=b.offsetHeight;   /* the height is not written on the root: nothing on this page reads it, and the write restyled the whole document */
      var all=document.body.querySelectorAll('body>*,body>*>*');   /* everything on this page that is fixed or sticky */
''')

if __name__ == '__main__':
    s = open(PATH, encoding='utf-8').read()
    for what, old, new in P:
        n = s.count(old)
        if n != 1: sys.exit('%s: anchor found %d times\n%s' % (what, n, old[:120]))
        s = s.replace(old, new)
    open(PATH, 'w', encoding='utf-8').write(s)
    print('umbra.html: %d patches, %d bytes' % (len(P), len(s.encode())))

// What this device does with the page. Runs only when the address has ?diag (and stays on across the page switch until ?diag=0).
// Nothing here runs for ordinary visitors: the pages load this file only when asked.
;(function(){
  try{ if(/[?&]diag=0\b/.test(location.search)){ sessionStorage.removeItem('tq_diag'); return } sessionStorage.setItem('tq_diag','1') }catch(e){}
  if(window.__tqDiag) return; window.__tqDiag=1;
  var T0=performance.now();
  var el=document.createElement('pre');
  el.style.cssText='position:fixed;z-index:2147483000;left:6px;right:6px;bottom:6px;max-height:62vh;overflow:auto;margin:0;padding:9px 11px;border-radius:10px;background:rgba(0,0,0,.86);color:#fff;font:10.5px/1.42 ui-monospace,Menlo,Consolas,monospace;white-space:pre-wrap;word-break:break-word;-webkit-user-select:text;user-select:text;pointer-events:auto';
  function mount(){ (document.body||document.documentElement).appendChild(el) } if(document.body) mount(); else addEventListener('DOMContentLoaded',mount);
  var small=0; el.addEventListener('click',function(){ small=!small; el.style.maxHeight=small?'2.9em':'62vh' });

  // long tasks (not reported by Safari: the line then says so)
  var lt=[], ltOk=0; try{ new PerformanceObserver(function(l){ l.getEntries().forEach(function(e){ lt.push(e.duration) }) }).observe({type:'longtask',buffered:true}); ltOk=1 }catch(e){}
  var errs=0, lastErr=''; addEventListener('error',function(e){ errs++; lastErr=String(e&&e.message||'').slice(0,90) }); addEventListener('unhandledrejection',function(){ errs++ });

  // frames: the last 300, and the whole visit
  var fr=[], last=0, all=0, o50=0, o100=0, worst=0, worstAt=0, scr=0, sFr=0, sO34=0, sWorst=0;
  addEventListener('scroll',function(){ scr=performance.now() },{passive:true,capture:true});
  function raf(t){ if(last){ var d=t-last; fr.push(d); if(fr.length>300) fr.shift(); all++; if(d>50) o50++; if(d>100) o100++; if(d>worst&&t-T0>1500){ worst=d; worstAt=t }
      if(t-scr<250){ sFr++; if(d>34) sO34++; if(d>sWorst) sWorst=d } }
    last=t; requestAnimationFrame(raf) } requestAnimationFrame(raf);

  // when the 3D of the industry pages became ready
  var ready=0; (function w(){ if(document.body&&document.body.classList.contains('ready')){ ready=performance.now(); return } if(performance.now()-T0<60000) setTimeout(w,50) })();

  // lost graphics contexts
  var lost=0, seen=[]; function watch(){ [].forEach.call(document.querySelectorAll('canvas'),function(c){ if(seen.indexOf(c)<0){ seen.push(c); c.addEventListener('webglcontextlost',function(){ lost++ }) } }) }

  var gpu=''; try{ var g=document.createElement('canvas').getContext('webgl'), d=g.getExtension('WEBGL_debug_renderer_info'); gpu=(d?g.getParameter(d.UNMASKED_RENDERER_WEBGL):g.getParameter(g.RENDERER))||'?'; var lc=g.getExtension('WEBGL_lose_context'); lc&&lc.loseContext() }catch(e){ gpu='no webgl' }

  // the heights the browser reports: 100vh against what is really visible
  var pr=document.createElement('div'); pr.style.cssText='position:fixed;left:0;top:0;width:0;visibility:hidden;pointer-events:none';
  function unit(u){ try{ pr.style.height='100'+u; if(!pr.parentNode) document.documentElement.appendChild(pr); return Math.round(pr.getBoundingClientRect().height) }catch(e){ return 0 } }

  function s2(v){ return (v/1000).toFixed(1)+' s' }
  function tick(){ watch(); var n=navigator, c=n.connection||{}, L=[];
    L.push('TQ diag · '+location.pathname+' · '+new Date().toISOString().slice(11,19)+' UTC · tap to fold');
    L.push(n.userAgent.replace(/Mozilla\/5\.0 |AppleWebKit\/[\d.]+ |\(KHTML, like Gecko\) /g,''));
    var vv=window.visualViewport;
    L.push('screen '+innerWidth+'×'+innerHeight+' @'+devicePixelRatio+(vv?' · visible '+Math.round(vv.width)+'×'+Math.round(vv.height):'')+' · 100vh '+unit('vh')+' · svh '+unit('svh')+' · dvh '+unit('dvh')+' · lvh '+unit('lvh'));
    L.push('cores '+(n.hardwareConcurrency||'?')+' · memory '+(n.deviceMemory||'?')+' GB · network '+(c.effectiveType||'?')+(c.downlink?' '+c.downlink+' Mbit':'')+(c.saveData?' · data saver':''));
    L.push('GPU: '+gpu);
    var cs=[].slice.call(document.querySelectorAll('canvas')), px=0; cs.forEach(function(c){ px+=c.width*c.height });
    L.push('canvases '+cs.length+' · '+(px/1e6).toFixed(1)+' Mpx in all'+(cs[0]?' · first '+cs[0].width+'×'+cs[0].height:'')+' · contexts lost '+lost);
    var vs=[].slice.call(document.querySelectorAll('video')), pl=vs.filter(function(v){ return !v.paused&&!v.ended }).length; if(vs.length) L.push('films playing '+pl+' of '+vs.length);
    var nv=performance.getEntriesByType('navigation')[0], fcp=performance.getEntriesByName('first-contentful-paint')[0], sw=0; try{ sw=document.documentElement.classList.contains('tq-swin') }catch(e){}
    L.push('loading: html '+(nv?s2(nv.responseEnd):'?')+' · first paint '+(fcp?s2(fcp.startTime):'?')+' · load '+(nv&&nv.loadEventEnd?s2(nv.loadEventEnd):'…')+(document.querySelector('#gl')?' · 3D ready '+(ready?s2(ready):'…'):'')+(sw?' · came by the switch':''));
    try{ var rs=performance.getEntriesByType('resource'), kb=0; rs.forEach(function(r){ kb+=(r.transferSize||0) }); L.push('files '+rs.length+' · '+Math.round(kb/1024)+' KB over the network') }catch(e){}
    if(fr.length>20){ var a=fr.reduce(function(x,y){ return x+y },0)/fr.length; L.push('frames now: '+(1000/a).toFixed(0)+' a second · longest '+Math.max.apply(0,fr).toFixed(0)+' ms · over 34 ms: '+fr.filter(function(x){ return x>34 }).length+' of '+fr.length) }
    L.push('whole visit: '+all+' frames · over 50 ms: '+o50+' · over 100 ms: '+o100+' · worst '+worst.toFixed(0)+' ms'+(worstAt?' at '+s2(worstAt):''));
    if(sFr) L.push('while scrolling: '+sFr+' frames · over 34 ms: '+sO34+' · worst '+sWorst.toFixed(0)+' ms');
    try{ var q=window.TQ; if(q&&q.fps!=null) L.push('3D: '+(typeof q.fps==='function'?q.fps():q.fps)) }catch(e){}
    try{ (window.__diagExtra?window.__diagExtra():[]).forEach(function(x){ L.push(x) }) }catch(e){}
    var hint=document.querySelector('.cs'); if(hint&&innerWidth<=880){ var hb=hint.getBoundingClientRect(), vis=vv?vv.height:innerHeight; L.push('tap button: bottom edge '+Math.round(hb.bottom)+' of '+Math.round(vis)+' visible'+(hb.bottom>vis?' · UNDER THE BROWSER BAR':'')) }
    L.push(ltOk?('long tasks: '+lt.length+' · together '+Math.round(lt.reduce(function(x,y){ return x+y },0))+' ms · longest '+Math.round(Math.max.apply(0,[0].concat(lt)))+' ms'):'long tasks: this browser does not report them'); L.push('errors '+errs+(lastErr?' · '+lastErr:''));
    el.textContent=L.join('\n') }
  setInterval(tick,1000); setTimeout(tick,60);
})();

// A panel that shows what this device does with the page. It appears only with ?diag in the address; without it nothing runs.
// Drop it at the end of the page's script. Add project lines through window.__diagExtra = () => ['tier: phone', 'frames at rest: 120 of 300'].
;(function(){ if(!/[?&]diag\b/.test(location.search)) return;
  const el=document.createElement('pre'); el.style.cssText='position:fixed;z-index:99999;left:8px;bottom:8px;max-width:calc(100vw - 16px);max-height:70vh;overflow:auto;margin:0;padding:10px 12px;border-radius:10px;background:rgba(0,0,0,.84);color:#fff;font:11px/1.45 ui-monospace,Menlo,Consolas,monospace;white-space:pre-wrap;word-break:break-word;user-select:text;-webkit-user-select:text'; document.body.appendChild(el);
  const lt=[]; try{ new PerformanceObserver(l=>l.getEntries().forEach(e=>lt.push(e.duration))).observe({type:'longtask',buffered:true}) }catch(e){}
  let errs=0; addEventListener('error',()=>errs++); addEventListener('unhandledrejection',()=>errs++);
  const fr=[]; let last=0; const raf=t=>{ if(last) fr.push(t-last); last=t; if(fr.length>300) fr.shift(); requestAnimationFrame(raf) }; requestAnimationFrame(raf);
  let gpu=''; try{ const g=document.createElement('canvas').getContext('webgl'), d=g.getExtension('WEBGL_debug_renderer_info'); gpu=(d?g.getParameter(d.UNMASKED_RENDERER_WEBGL):g.getParameter(g.RENDERER))||'?' }catch(e){ gpu='no webgl' }
  const s2=v=>(v/1000).toFixed(1)+' s';
  const tick=()=>{ const n=navigator, c=n.connection||{}, L=[];
    L.push((document.title||location.host)+' · '+new Date().toISOString().slice(0,16).replace('T',' '));
    L.push(n.userAgent.replace(/Mozilla\/5\.0 |AppleWebKit\/[\d.]+ |\(KHTML, like Gecko\) /g,''));
    L.push('screen '+innerWidth+'×'+innerHeight+' @'+devicePixelRatio+' · cores '+(n.hardwareConcurrency||'?')+' · memory '+(n.deviceMemory||'?')+' GB · network '+(c.effectiveType||'?')+(c.downlink?' '+c.downlink+' Mbit':''));
    L.push('GPU: '+gpu);
    const cv=document.querySelector('canvas'); if(cv) L.push('canvas '+cv.width+'×'+cv.height);
    try{ (window.__diagExtra?window.__diagExtra():[]).forEach(x=>L.push(x)) }catch(e){ L.push('extra: '+e.message) }
    const nv=performance.getEntriesByType('navigation')[0], fcp=performance.getEntriesByName('first-contentful-paint')[0];
    L.push('loading: html '+(nv?s2(nv.responseEnd):'?')+' · first paint '+(fcp?s2(fcp.startTime):'?')+' · load '+(nv&&nv.loadEventEnd?s2(nv.loadEventEnd):'…'));
    if(fr.length>20){ const a=fr.reduce((x,y)=>x+y,0)/fr.length; L.push('frames (last '+fr.length+'): '+(1000/a).toFixed(0)+' a second · longest '+Math.max(...fr).toFixed(0)+' ms · over 34 ms: '+fr.filter(x=>x>34).length) }
    L.push('long tasks: '+lt.length+' · together '+Math.round(lt.reduce((x,y)=>x+y,0))+' ms · longest '+Math.round(Math.max(0,...lt))+' ms · errors '+errs);
    el.textContent=L.join('\n') };
  setInterval(tick,1000); tick() })();

#!/usr/bin/env node
// What a page costs, measured on every axis at once: loading, standing still, moving.
//   node probe.js <url> [--phone] [--routes "#/a,#/b"] [--net 4g|3g|fast|none] [--cpu 4] [--depths 6] [--settle 40] [--size 1100x620] [--json out.json]
// Prints a table and a list of findings. Counts (frames, draw calls, callbacks, bytes) are exact on any machine;
// times on a machine without a real GPU say little about the GPU — the printed note says which renderer was used.
let pw;try{pw=require('playwright')}catch(e){pw=require('/opt/npm-tools/node_modules/playwright')}
const {chromium}=pw;const fs=require('fs');
const A=process.argv.slice(2),url=A.find(a=>!a.startsWith('--')),opt=(k,d)=>{const i=A.indexOf('--'+k);return i<0?d:(A[i+1]&&!A[i+1].startsWith('--')?A[i+1]:true)};
if(!url){console.error('usage: node probe.js <url> [--phone] [--routes "#/a,#/b"] [--net 4g] [--cpu 4] [--depths 6] [--json out.json]');process.exit(1)}
const PHONE=!!opt('phone',false),NET=opt('net','4g'),CPU=+opt('cpu',PHONE?4:1),DEPTHS=+opt('depths',6),SETTLE=+opt('settle',40),SIZE=(m=>m?{width:+m[1],height:+m[2]}:null)(/^(\d+)x(\d+)$/.exec(String(opt('size','')))),ROUTES=String(opt('routes','')).split(',').filter(Boolean);
const NETS={'3g':[1.6e6/8,750e3/8,150],'4g':[9e6/8,9e6/8,85],'fast':[50e6/8,20e6/8,20],'none':null};
const INIT=()=>{ // runs in the page before anything else: counters only, nothing is changed
  const P=window.__probe={raf:0,rafBy:{},draw:0,drawBy:{},clear:0,tex:0,timers:0,timerBy:{},mut:0,ctx:[],frames:[],lt:[],on:false};
  const where=(skip)=>{const s=(new Error().stack||'').split('\n').slice(skip).filter(l=>!/__probe|probe\.js/.test(l)).slice(0,3).map(l=>l.trim().replace(/^at /,'').replace(/https?:\/\/[^/]+\//,'').replace(/\?[^:)]*/,'').slice(0,80));return s.join(' < ')};
  const r0=window.requestAnimationFrame.bind(window);let lastT=0;
  window.requestAnimationFrame=function(cb){let w=null;if(P.on&&Math.random()<.05)w=where(3);return r0(function(t){if(P.on){P.raf++;if(w)P.rafBy[w]=(P.rafBy[w]||0)+20}return cb(t)})};
  const tick=t=>{if(P.on&&lastT)P.frames.push(t-lastT);lastT=t;r0(tick)};r0(tick);
  for(const n of ['setInterval','setTimeout']){const f0=window[n].bind(window);window[n]=function(cb,ms,...a){if(typeof cb!=='function')return f0(cb,ms,...a);let w=null;if(P.on&&Math.random()<.1)w=n+' '+(ms|0)+'ms '+where(3);return f0(function(...b){if(P.on){P.timers++;if(w)P.timerBy[w]=(P.timerBy[w]||0)+10}return cb.apply(this,b)},ms,...a)}}
  const wrapGL=(gl,kind)=>{if(!gl||gl.__probed)return gl;try{gl.__probed=1}catch(e){}P.ctx.push(kind);
    for(const n of ['drawArrays','drawElements','drawArraysInstanced','drawElementsInstanced','drawRangeElements','drawBuffers']){const f=gl[n];if(typeof f!=='function'||n==='drawBuffers')continue;gl[n]=function(...a){if(P.on){P.draw++;if(Math.random()<.004){const w=where(3);P.drawBy[w]=(P.drawBy[w]||0)+250}}return f.apply(this,a)}}
    const c=gl.clear;gl.clear=function(...a){if(P.on)P.clear++;return c.apply(this,a)};
    for(const n of ['texImage2D','texSubImage2D','compressedTexImage2D','texStorage2D']){const f=gl[n];if(typeof f!=='function')continue;gl[n]=function(...a){if(P.on)P.tex++;return f.apply(this,a)}}return gl};
  for(const C of [window.HTMLCanvasElement,window.OffscreenCanvas]){if(!C)continue;const g0=C.prototype.getContext;C.prototype.getContext=function(type,...a){const ctx=g0.call(this,type,...a);if(ctx&&/webgl/.test(type))return wrapGL(ctx,type);if(ctx&&type==='2d'&&!ctx.__probed){try{ctx.__probed=1}catch(e){}P.ctx.push('2d');for(const n of ['drawImage','fillRect','fill','stroke','putImageData','fillText']){const f=ctx[n];ctx[n]=function(...b){if(P.on)P.draw++;return f.apply(this,b)}}}return ctx}}
  try{new PerformanceObserver(l=>l.getEntries().forEach(e=>P.lt.push([Math.round(e.startTime),Math.round(e.duration)]))).observe({type:'longtask',buffered:true})}catch(e){}
  try{new PerformanceObserver(l=>l.getEntries().forEach(e=>{P.lcp=Math.round(e.startTime)})).observe({type:'largest-contentful-paint',buffered:true})}catch(e){}
  addEventListener('DOMContentLoaded',()=>{try{new MutationObserver(m=>{if(P.on)P.mut+=m.length}).observe(document.documentElement,{subtree:true,childList:true,attributes:true,characterData:true})}catch(e){}});
  window.__probeStart=()=>{P.raf=0;P.rafBy={};P.draw=0;P.drawBy={};P.clear=0;P.tex=0;P.timers=0;P.timerBy={};P.mut=0;P.frames=[];P.t0=performance.now();P.on=true};
  window.__probeStop=()=>{P.on=false;const s=(P.frames.slice().sort((a,b)=>a-b)),q=p=>s.length?+s[Math.min(s.length-1,Math.floor(s.length*p))].toFixed(1):null,top=o=>Object.entries(o).sort((a,b)=>b[1]-a[1]).slice(0,3);
    return {sec:(performance.now()-P.t0)/1000,raf:P.raf,draw:P.draw,clear:P.clear,tex:P.tex,timers:P.timers,mut:P.mut,ticks:P.frames.length,p50:q(.5),p95:q(.95),over50:s.filter(x=>x>50).length,rafBy:top(P.rafBy),drawBy:top(P.drawBy),timerBy:top(P.timerBy),
      anims:(document.getAnimations?document.getAnimations().filter(a=>a.playState==='running').length:0),videos:[...document.querySelectorAll('video')].filter(v=>!v.paused&&!v.ended).length}};
};
const kb=n=>(n/1024).toFixed(0)+' KB';
(async()=>{
  const b=await chromium.launch({args:['--no-sandbox','--ignore-gpu-blocklist','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required']});
  let SOFT=false;{const c0=await b.newContext(),p0=await c0.newPage();SOFT=/swiftshader|llvmpipe|software/i.test(await p0.evaluate(()=>{try{const g=document.createElement('canvas').getContext('webgl'),d=g.getExtension('WEBGL_debug_renderer_info');return d?g.getParameter(d.UNMASKED_RENDERER_WEBGL):''}catch(e){return ''}}));await c0.close()}
  const c=await b.newContext(PHONE?{viewport:{width:390,height:844},isMobile:true,hasTouch:true,deviceScaleFactor:SOFT?1:2,userAgent:'Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Mobile Safari/537.36'}:{viewport:SIZE||{width:1440,height:810}});
  const p=await c.newPage();await p.addInitScript(INIT);const cdp=await c.newCDPSession(p);await cdp.send('Performance.enable');await cdp.send('Network.enable');
  if(NETS[NET])await cdp.send('Network.emulateNetworkConditions',{offline:false,downloadThroughput:NETS[NET][0],uploadThroughput:NETS[NET][1],latency:NETS[NET][2]});
  if(CPU>1)await cdp.send('Emulation.setCPUThrottlingRate',{rate:CPU});
  const reqs=new Map(),errs=[];p.on('pageerror',e=>errs.push(e.message.slice(0,140)));p.on('console',m=>{if(m.type()==='error')errs.push('console: '+m.text().slice(0,140))});
  cdp.on('Network.responseReceived',e=>{const h=Object.fromEntries(Object.entries(e.response.headers).map(([k,v])=>[k.toLowerCase(),v]));reqs.set(e.requestId,{url:e.response.url,type:e.type,status:e.response.status,enc:h['content-encoding']||'',cc:h['cache-control']||'',mime:e.response.mimeType,bytes:0,t:0,cache:e.response.fromDiskCache})});
  cdp.on('Network.loadingFinished',e=>{const r=reqs.get(e.requestId);if(r){r.bytes=e.encodedDataLength;r.t=e.timestamp}});
  const metrics=async()=>Object.fromEntries((await cdp.send('Performance.getMetrics')).metrics.map(m=>[m.name,m.value]));
  const findings=[],out={url,profile:PHONE?'phone':'desktop',net:NET,cpu:CPU};
  // ---------- 1. loading
  const t0=Date.now();await p.goto(url,{waitUntil:'load',timeout:120000}).catch(e=>errs.push('goto: '+e.message.slice(0,100)));
  let quiet=0,last=-1;for(let i=0;i<120;i++){await p.waitForTimeout(500);const n=[...reqs.values()].filter(r=>r.bytes).length;if(n===last){if(++quiet>=6)break}else quiet=0;last=n}
  const paint=await p.evaluate(()=>{const g=n=>{const e=performance.getEntriesByName(n)[0];return e?Math.round(e.startTime):null};let lcp=window.__probe.lcp||null;const nav=performance.getEntriesByType('navigation')[0];return {fcp:g('first-contentful-paint'),lcp,dcl:nav?Math.round(nav.domContentLoadedEventEnd):null,load:nav?Math.round(nav.loadEventEnd):null,lt:window.__probe.lt,ctx:window.__probe.ctx,gpu:(()=>{try{const g=document.createElement('canvas').getContext('webgl');const d=g.getExtension('WEBGL_debug_renderer_info');return d?g.getParameter(d.UNMASKED_RENDERER_WEBGL):'?'}catch(e){return 'none'}})()}});
  const R=[...reqs.values()],tot=R.reduce((a,r)=>a+r.bytes,0),by={};R.forEach(r=>{by[r.type]=(by[r.type]||0)+r.bytes});
  const big=R.slice().sort((a,b)=>b.bytes-a.bytes).slice(0,10).map(r=>[kb(r.bytes),r.type,r.url.replace(/^https?:\/\/[^/]+/,'').slice(0,70),r.enc||'-']);
  const textual=r=>/javascript|json|css|html|svg|xml|text\/plain/.test(r.mime)&&!/^data:/.test(r.url);
  const raw=R.filter(r=>textual(r)&&r.bytes>3000&&!r.enc),weak=R.filter(r=>textual(r)&&r.bytes>30000&&r.enc==='gzip'),nocache=R.filter(r=>r.bytes>20000&&!/max-age=(\d{6,})|immutable/.test(r.cc)&&!/^data:|^blob:/.test(r.url)&&r.type!=='Document');
  const ltSum=paint.lt.reduce((a,x)=>a+x[1],0),ltMax=Math.max(0,...paint.lt.map(x=>x[1]));
  out.load={fcp:paint.fcp,lcp:paint.lcp,domReady:paint.dcl,load:paint.load,quietAfterMs:Date.now()-t0-3000,requests:R.length,bytes:tot,byType:by,longTasks:paint.lt.length,longTaskSum:ltSum,longTaskMax:ltMax,biggest:big,gpu:paint.gpu,contexts:paint.ctx};
  console.log(`\n${url}  [${out.profile}, net ${NET}, cpu x${CPU}]\nrenderer: ${paint.gpu}${/swiftshader|llvmpipe|software/i.test(paint.gpu)?'  (software, drawn at 1 device pixel per css pixel: counts are exact, GPU times are not)':''}`);
  console.log(`\nLOADING  first paint ${paint.fcp} ms · largest paint ${paint.lcp} ms · dom ready ${paint.dcl} ms · load ${paint.load} ms · network quiet ~${out.load.quietAfterMs} ms`);
  console.log(`         ${R.length} requests, ${kb(tot)}: `+Object.entries(by).sort((a,b)=>b[1]-a[1]).map(([k,v])=>k+' '+kb(v)).join(' · '));
  console.log(`         long tasks ${paint.lt.length}, together ${ltSum} ms, longest ${ltMax} ms`);
  console.log('         biggest:');big.forEach(x=>console.log('           '+x.join('  ')));
  if(raw.length)findings.push(`LOAD  ${raw.length} text files arrive uncompressed (${kb(raw.reduce((a,r)=>a+r.bytes,0))}): ${raw.slice(0,3).map(r=>r.url.split('/').pop().slice(0,30)).join(', ')}`);
  if(weak.length)findings.push(`LOAD  ${weak.length} big text files use gzip, not brotli (${kb(weak.reduce((a,r)=>a+r.bytes,0))})`);
  if(nocache.length)findings.push(`LOAD  ${nocache.length} files over 20 KB have no long cache lifetime (${kb(nocache.reduce((a,r)=>a+r.bytes,0))}): a second visit downloads them again. e.g. ${nocache.slice(0,2).map(r=>r.url.split('/').pop().slice(0,30)+' ['+(r.cc||'no cache-control')+']').join(', ')}`);
  if(ltMax>250)findings.push(`LOAD  a single task blocks the page for ${ltMax} ms (cpu x${CPU}); long tasks together ${ltSum} ms`);
  if(paint.fcp>1800)findings.push(`LOAD  first paint at ${paint.fcp} ms`);
  // ---------- 2. standing still, at several depths of every page
  if(NETS[NET])await cdp.send('Network.emulateNetworkConditions',{offline:false,downloadThroughput:-1,uploadThroughput:-1,latency:0});
  if(CPU>1)await cdp.send('Emulation.setCPUThrottlingRate',{rate:1});
  // a place counts as settled when the page keeps the screen's pace for two seconds running, or when the patience runs out
  const settle=async()=>{await p.waitForTimeout(3000);let ok=0,waited=3;while(waited<SETTLE&&ok<2){await p.evaluate(()=>window.__probeStart());await p.waitForTimeout(1000);const r=await p.evaluate(()=>window.__probeStop());waited++;ok=r.ticks/r.sec>=45?ok+1:0}return waited};
  const scrollTo=y=>p.evaluate(y=>{try{if(window.lenis&&window.lenis.scrollTo)window.lenis.scrollTo(y,{immediate:true,force:true})}catch(e){}window.scrollTo(0,y)},y);
  const rest=[];console.log('\nSTANDING STILL  (each place is given up to '+SETTLE+' s to settle, then 4 s are measured; per second)\n  place                          ticks  rAF cb  draws  /frame  timers  dom  js+layout%  css-anim video');
  for(const route of ['',...ROUTES]){if(route){await p.evaluate(r=>{if(r.startsWith('#'))location.hash=r.slice(1);else location.href=r},route);await p.waitForTimeout(2500)}
    const H=await p.evaluate(()=>Math.max(0,document.documentElement.scrollHeight-innerHeight)),n=Math.max(1,Math.min(DEPTHS,Math.ceil(H/900)));
    for(let k=0;k<=n;k++){const y=Math.round(H*k/n);await scrollTo(y);const waited=await settle();const m0=await metrics();await p.evaluate(()=>window.__probeStart());await p.waitForTimeout(4000);const r=await p.evaluate(()=>window.__probeStop()),m1=await metrics();
      const s=r.sec,row={place:(route||'/')+' @'+y,ticks:r.ticks/s,raf:r.raf/s,draw:r.draw/s,perFrame:r.draw/Math.max(1,Math.min(r.ticks,r.raf||r.ticks)),timers:r.timers/s,mut:r.mut/s,main:((m1.ScriptDuration-m0.ScriptDuration)+(m1.LayoutDuration-m0.LayoutDuration)+(m1.RecalcStyleDuration-m0.RecalcStyleDuration))/s*100,script:(m1.ScriptDuration-m0.ScriptDuration)/s*100,layouts:(m1.LayoutCount-m0.LayoutCount)/s,anims:r.anims,videos:r.videos,waited,rafBy:r.rafBy,drawBy:r.drawBy,timerBy:r.timerBy};rest.push(row);
      console.log('  '+row.place.padEnd(30).slice(0,30)+String(Math.round(row.ticks)).padStart(6)+String(Math.round(row.raf)).padStart(8)+String(Math.round(row.draw)).padStart(7)+String(Math.round(row.perFrame)).padStart(8)+String(Math.round(row.timers)).padStart(8)+String(Math.round(row.mut)).padStart(5)+String(Math.min(100,Math.round(row.main))).padStart(10)+'%'+String(row.anims).padStart(9)+String(row.videos).padStart(6)+(waited>=SETTLE?'   never settled':''))}}
  out.rest=rest;
  const drawing=rest.filter(r=>r.draw>5&&r.perFrame>8),light=rest.filter(r=>r.draw>5&&r.perFrame<=8),busy=rest.filter(r=>r.main>20),loops=rest.filter(r=>r.raf>30&&r.draw<=5),choke=rest.filter(r=>r.ticks<45);
  if(drawing.length){const w=drawing.sort((a,b)=>b.draw-a.draw)[0];findings.push(`REST  the whole scene is redrawn while nothing moves at ${drawing.length} of ${rest.length} places (worst ${w.place}: ${Math.round(w.perFrame)} draw calls a frame, ${Math.round(w.draw)}/s, script and layout take ${Math.min(100,Math.round(w.main))}% of the main thread). Drawn from: ${(w.drawBy[0]||['?'])[0]} · loop kept alive by: ${(w.rafBy[0]||['?'])[0]}`)}
  if(light.length)console.log(`  note: ${light.length} places draw a few screen passes every frame at rest (${Math.round(light[0].perFrame)} a frame at ${light[0].place}) — cheap, but ask what changes on screen there`);
  if(loops.length){const w=loops.sort((a,b)=>b.raf-a.raf)[0];findings.push(`REST  ${loops.length} places run a frame callback every tick with nothing to draw (${w.place}: ${Math.round(w.raf)}/s, costing ${Math.round(w.main)}% of the main thread): ${(w.rafBy[0]||['?'])[0]}`)}
  if(busy.length){const w=busy.sort((a,b)=>b.main-a.main)[0];findings.push(`REST  script and layout take ${Math.min(100,Math.round(w.main))}% of the main thread at rest at ${w.place} (script ${Math.round(w.script)}%, ${Math.round(w.layouts)} layouts/s, ${Math.round(w.mut)} DOM changes/s)`)}
  if(choke.length)findings.push(`REST  the page cannot keep the screen's pace while standing still at ${choke.length} places (${choke.slice(0,3).map(r=>r.place+' '+Math.round(r.ticks)+'/s').join(', ')})`);
  const tm=rest.filter(r=>r.timers>20);if(tm.length)findings.push(`REST  timers fire ${Math.round(tm[0].timers)}/s at ${tm[0].place}: ${(tm[0].timerBy[0]||['?'])[0]}`);
  const vd=rest.filter(r=>r.videos>0&&r!==rest[0]);if(vd.length)findings.push(`REST  a video keeps playing at ${vd.length} places away from the top (is it on screen there?)`);
  // ---------- 3. moving: a wheel scroll down the first page
  if(ROUTES.length)await p.evaluate(()=>{location.hash=''}).catch(()=>{});await scrollTo(0);await p.waitForTimeout(2500);
  const m0=await metrics();await p.evaluate(()=>window.__probeStart());await p.mouse.move(400,400);const y0=await p.evaluate(()=>scrollY);for(let i=0;i<70;i++){await p.mouse.wheel(0,PHONE?90:140);await p.waitForTimeout(80);if(i===8&&Math.abs(await p.evaluate(()=>scrollY)-y0)<40){for(let k=0;k<60;k++){await p.evaluate(d=>{try{if(window.lenis&&window.lenis.scrollTo){window.lenis.scrollTo(scrollY+d,{immediate:true,force:true});return}}catch(e){}window.scrollBy(0,d)},PHONE?90:140);await p.waitForTimeout(80)}break}}
  const moved=Math.round(await p.evaluate(()=>scrollY)-y0);
  const mv=await p.evaluate(()=>window.__probeStop()),m1=await metrics();const lt2=await p.evaluate(()=>window.__probe.lt.length);
  out.move={ticksPerSec:mv.ticks/mv.sec,p50:mv.p50,p95:mv.p95,over50:mv.over50,drawPerFrame:mv.raf?mv.draw/Math.max(1,Math.min(mv.ticks,mv.raf)):0,texUploads:mv.tex,main:((m1.ScriptDuration-m0.ScriptDuration)+(m1.LayoutDuration-m0.LayoutDuration)+(m1.RecalcStyleDuration-m0.RecalcStyleDuration))/mv.sec*100,drawsPerSec:mv.draw/mv.sec,layoutsPerSec:(m1.LayoutCount-m0.LayoutCount)/mv.sec};
  console.log(`\nMOVING  (scrolled ${moved} px in ${mv.sec.toFixed(1)} s)  frames ${Math.round(out.move.ticksPerSec)}/s · frame p50 ${mv.p50} ms, p95 ${mv.p95} ms · frames over 50 ms: ${mv.over50} · draw calls ${Math.round(out.move.drawsPerSec)}/s · texture uploads ${mv.tex} · script and layout ${Math.round(out.move.main)}% of the main thread · layouts ${Math.round(out.move.layoutsPerSec)}/s`);
  if(mv.over50>3)findings.push(`MOVE  ${mv.over50} frames over 50 ms during the scroll (p95 ${mv.p95} ms, script and layout ${Math.round(out.move.main)}%)`);
  if(mv.tex>20)findings.push(`MOVE  ${mv.tex} texture uploads during the scroll (work that could be done before or between movements)`);
  if(out.move.layoutsPerSec>90)findings.push(`MOVE  ${Math.round(out.move.layoutsPerSec)} layouts a second during the scroll (reads and writes of layout mixed in one frame?)`);
  if(errs.length)findings.push('ERRORS  '+[...new Set(errs)].slice(0,4).join(' | '));
  out.findings=findings;console.log('\nFINDINGS'+(findings.length?'':'  none by these thresholds — that is not "all fine": read the numbers'));findings.forEach((f,i)=>console.log(' '+(i+1)+'. '+f));
  if(opt('json'))fs.writeFileSync(opt('json'),JSON.stringify(out,null,1));await b.close()})().catch(e=>{console.error(e);process.exit(1)});

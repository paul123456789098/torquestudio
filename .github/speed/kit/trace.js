// node trace.js <url> [--w 1512 --h 827 --wait 25] : main-thread cost by kind during a stepped scroll; long tasks with what they were made of and the scroll position
let pw;try{pw=require('playwright')}catch(e){pw=require('/opt/npm-tools/node_modules/playwright')}const {chromium,devices}=pw;const fs=require('fs');
const A=process.argv.slice(2),url=A[0],opt=(k,d)=>{const i=A.indexOf('--'+k);return i>=0?+A[i+1]:d};
(async()=>{const b=await chromium.launch({args:['--no-sandbox','--ignore-gpu-blocklist','--enable-unsafe-swiftshader']});
 const c=await b.newContext({viewport:{width:opt('w',1512),height:opt('h',827)}});const p=await c.newPage();
 await p.addInitScript(()=>{window.__TQGPU=1});
 await p.goto(url,{waitUntil:'load',timeout:120000});await p.waitForTimeout(opt('wait',25)*1000);
 await b.startTracing(p,{categories:['devtools.timeline','blink.user_timing','disabled-by-default-devtools.timeline']});
 const H=await p.evaluate(()=>document.documentElement.scrollHeight);
 for(let y=0;y<H;y+=200){await p.evaluate(v=>performance.mark('Y'+Math.round(scrollY)),0);await p.mouse.wheel(0,200);await p.waitForTimeout(300)}
 await p.waitForTimeout(1500);
 const buf=await b.stopTracing();await b.close();
 const ev=JSON.parse(buf.toString()).traceEvents;
 const marks=ev.filter(e=>e.cat&&e.cat.includes('blink.user_timing')&&/^Y\d+$/.test(e.name)).map(e=>({ts:e.ts,y:+e.name.slice(1)})).sort((a,b)=>a.ts-b.ts);
 const yAt=ts=>{let y=0;for(const m of marks){if(m.ts>ts)break;y=m.y}return y};
 const mainTid=(()=>{const m=ev.find(e=>e.name==='thread_name'&&e.args&&e.args.name==='CrRendererMain');return m&&[m.pid,m.tid]})();
 const X=ev.filter(e=>e.ph==='X'&&e.dur&&e.pid===mainTid[0]&&e.tid===mainTid[1]&&marks.length&&e.ts>=marks[0].ts);
 const kinds={};const leaf=['Layout','UpdateLayoutTree','Paint','PrePaint','Layerize','Commit','FunctionCall','EvaluateScript','TimerFire','FireAnimationFrame','EventDispatch','Decode Image','ParseHTML','HitTest','IntersectionObserverController::computeIntersections','UpdateLayer','CompositeLayers','RasterTask','GPUTask','MinorGC','MajorGC','V8.GC_MC_BACKGROUND_MARKING'];
 for(const e of X)if(leaf.includes(e.name))kinds[e.name]=(kinds[e.name]||0)+e.dur/1000;
 console.log('page height',H,'| main-thread ms by kind during the scroll:',Object.entries(kinds).sort((a,b)=>b[1]-a[1]).map(([k,v])=>k+' '+Math.round(v)).join(', '));
 const tasks=X.filter(e=>e.name==='RunTask'&&e.dur>40000).sort((a,b)=>b.dur-a.dur).slice(0,22);
 for(const t of tasks.sort((a,b)=>a.ts-b.ts)){const inside=X.filter(e=>e!==t&&e.ts>=t.ts&&e.ts+e.dur<=t.ts+t.dur&&leaf.includes(e.name));const agg={};for(const e of inside)agg[e.name]=(agg[e.name]||0)+e.dur/1000;
  const fc=inside.filter(e=>(e.name==='FunctionCall'||e.name==='EvaluateScript'||e.name==='EventDispatch'||e.name==='TimerFire')).sort((a,b)=>b.dur-a.dur)[0];let who='';if(fc){const d=fc.args&&fc.args.data||{};who=(d.functionName||d.type||'')+'@'+String(d.url||'').split('/').slice(-2).join('/').split('?')[0]+':'+(d.lineNumber||'')+':'+(d.columnNumber||'')}
  const lay=inside.filter(e=>e.name==='Layout').sort((a,b)=>b.dur-a.dur)[0];const ln=lay&&lay.args&&lay.args.beginData?(' layoutObjs '+lay.args.beginData.dirtyObjects+'/'+lay.args.beginData.totalObjects):'';
  const st=inside.filter(e=>e.name==='UpdateLayoutTree').sort((a,b)=>b.dur-a.dur)[0];const sn=st&&st.args?(' styleElems '+(st.args.elementCount||'')):'';
  console.log(String(Math.round(t.dur/1000)).padStart(5)+' ms  y≈'+yAt(t.ts)+'  '+Object.entries(agg).sort((a,b)=>b[1]-a[1]).slice(0,5).map(([k,v])=>k+' '+Math.round(v)).join(', ')+ln+sn+(who?'  top script: '+who:''))}
})();

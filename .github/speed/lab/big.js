// the longest single style / layout / paint / raster / decode steps of a first pass, with the place
const {chromium}=require('/opt/npm-tools/node_modules/playwright');const [,,port,pg,SP=2200,N=22]=process.argv;
(async()=>{const b=await chromium.launch({args:['--no-sandbox','--disable-gpu']});const p=await (await b.newContext({viewport:{width:1512,height:771}})).newPage();
if(!process.env.GL)await p.addInitScript(()=>{const g=HTMLCanvasElement.prototype.getContext;HTMLCanvasElement.prototype.getContext=function(t,...r){return /webgl/.test(t)?null:g.call(this,t,...r)}});
await p.goto('http://127.0.0.1:'+port+pg,{waitUntil:'load'}).catch(()=>{});await p.waitForTimeout(+(process.env.WAIT||4000));
await b.startTracing(p,{categories:['devtools.timeline','blink.user_timing','disabled-by-default-devtools.timeline','v8']});
await p.evaluate(async SP=>{const z=document.documentElement.scrollHeight-innerHeight;let y=0,k=0;await new Promise(d=>{const f=()=>{y=Math.min(z,y+SP/60);scrollTo({top:y,behavior:'instant'});if(k++%2===0)performance.mark('y'+Math.round(y));y<z?requestAnimationFrame(f):d()};requestAnimationFrame(f)})},+SP);
const t=JSON.parse((await b.stopTracing()).toString()).traceEvents.filter(e=>e.ts);const marks=t.filter(e=>/^y\d+$/.test(e.name)).sort((a,b)=>a.ts-b.ts);const at=ts=>{let r='';for(const m of marks){if(m.ts>ts)break;r=m.name}return r};
const S=t.filter(e=>e.dur>4000&&/^(UpdateLayoutTree|Layout|Paint|PrePaint|Commit|Layerize|RasterTask|Decode Image|Decode LazyPixelRef|ImageDecodeTask|EvaluateScript|FunctionCall|MajorGC|MinorGC|V8.GCFinalizeMC|V8.CompileCode|HitTest|ParseHTML|IntersectionObserverController::computeIntersections)$/.test(e.name)).sort((a,b)=>b.dur-a.dur).slice(0,+N);
for(const e of S){const d=e.args.data||e.args.beginData||{};console.log((e.dur/1000).toFixed(0)+' ms',e.name,at(e.ts),d.elementCount||e.args.elementCount||'',d.dirtyObjects?('dirty '+d.dirtyObjects+' of '+d.totalObjects):'',d.functionName?d.functionName+':'+d.lineNumber+':'+d.columnNumber:'',(d.clip||'')&&JSON.stringify(d.clip).slice(0,60))}
await b.close()})();

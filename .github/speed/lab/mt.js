// main thread by kind of work per stretch of a scroll: node mt.js <port> <page> [W H speed step]
const {chromium}=require('/opt/npm-tools/node_modules/playwright');const [,,port,page,W=1512,H=771,speed=1400,step=700]=process.argv;
(async()=>{const b=await chromium.launch({args:['--no-sandbox','--ignore-gpu-blocklist','--enable-unsafe-swiftshader']});const p=await (await b.newContext({viewport:{width:+W,height:+H}})).newPage();await p.route(/cal\.com|googletagmanager|google-analytics|clarity/,r=>r.abort());
await p.goto('http://127.0.0.1:'+port+page,{waitUntil:'load'});await p.waitForTimeout(5000);
const c=await b.newBrowserCDPSession();const ev=[];c.on('Tracing.dataCollected',e=>ev.push(...e.value));await c.send('Tracing.start',{traceConfig:{includedCategories:['devtools.timeline','blink.user_timing','disabled-by-default-devtools.timeline']},transferMode:'ReportEvents'});
// a fixed step a frame, so that the number of frames does not depend on the machine
const n=await p.evaluate(async([speed])=>{const H=document.documentElement.scrollHeight-innerHeight,d=speed/120;let n=0;for(let y=0;y<H;y+=d){await new Promise(r=>requestAnimationFrame(r));performance.mark('Y'+Math.round(y));window.scrollTo({top:y,behavior:'instant'});n++}return n},[+speed]);
const done=new Promise(r=>c.once('Tracing.tracingComplete',r));await c.send('Tracing.end');await done;
const main=ev.filter(e=>e.name==='UpdateLayoutTree').reduce((m,e)=>{m[e.pid+'/'+e.tid]=(m[e.pid+'/'+e.tid]||0)+1;return m},{});const key=Object.entries(main).sort((a,b)=>b[1]-a[1])[0][0];
const E=ev.filter(e=>e.pid+'/'+e.tid===key).sort((a,b)=>a.ts-b.ts);const marks=E.filter(e=>/^Y\d/.test(e.name)).map(e=>[e.ts,+e.name.slice(1)]);const at=t=>{let l=0,r=marks.length-1;while(l<r){const m=(l+r+1)>>1;marks[m][0]<=t?l=m:r=m-1}return marks[l]?marks[l][1]:0};
const K={UpdateLayoutTree:'style',Layout:'layout',PrePaint:'prepaint',Paint:'paint',Layerize:'layerize',Commit:'commit',FunctionCall:'js',FireAnimationFrame:'raf',HitTest:'hit',ParseHTML:'parse'};const B={};
for(const e of E){const k=K[e.name];if(!k||e.ph!=='X')continue;const y=Math.floor(at(e.ts)/step)*step;const q=B[y]=B[y]||{};q[k]=(q[k]||0)+e.dur/1000;if(k==='style')q.el=(q.el||0)+((e.args&&e.args.elementCount)||0);if(k==='layout')q.lc=(q.lc||0)+1}
const f=+step/(speed/120);console.log('ms a frame in this lab, '+n+' frames');for(const y of Object.keys(B).map(Number).sort((a,b)=>a-b)){const q=B[y];console.log(String(y).padStart(6),['raf','style','layout','prepaint','paint','layerize','commit'].map(k=>k+' '+((q[k]||0)/f).toFixed(1)).join('  '),' elements restyled a frame',((q.el||0)/f).toFixed(0),' layouts',((q.lc||0)/f).toFixed(1))}
await b.close()})();

// what the browser draws for one frame, layer by layer: node quads.js <port|url> <W> <H> <dpr> <y> <out.json>
const {chromium}=require('/opt/npm-tools/node_modules/playwright');const fs=require('fs');const [,,port,W,H,D,Y,out]=process.argv;
(async()=>{const b=await chromium.launch({args:['--no-sandbox','--ignore-gpu-blocklist','--enable-unsafe-swiftshader']});const p=await (await b.newContext({viewport:{width:+W,height:+H},deviceScaleFactor:+D})).newPage();
await p.addInitScript(()=>{for(const C of [window.WebGLRenderingContext,window.WebGL2RenderingContext]){const q=C.prototype.getParameter;C.prototype.getParameter=function(k){const v=q.call(this,k);return k===37446||k===7937?'ANGLE (Apple, ANGLE Metal Renderer: Apple M5, Unspecified Version)':v}}});
await p.route(/cal\.com|googletagmanager|google-analytics|clarity|lfeeder|linkedin/,r=>r.abort());
await p.goto(/^http/.test(port)?port:'http://127.0.0.1:'+port+'/',{waitUntil:'load'});await p.waitForTimeout(6000);
await p.evaluate(()=>{const c=[...document.querySelectorAll('button')].find(x=>/necessary/i.test(x.textContent));c&&c.click()});
const c=await p.context().newCDPSession(p);
await p.evaluate(async y=>{const a=scrollY;for(let i=1;i<=6;i++){scrollTo({top:a+(y-a)*i/6,behavior:'instant'});await new Promise(r=>requestAnimationFrame(r))}},+Y);await p.waitForTimeout(1500);
const ev=[];c.on('Tracing.dataCollected',e=>ev.push(...e.value));const done=new Promise(r=>c.once('Tracing.tracingComplete',r));
await c.send('Tracing.start',{transferMode:'ReportEvents',traceConfig:{includedCategories:['disabled-by-default-viz.quads','viz'],excludedCategories:['*']}});
await p.evaluate(async y=>{for(let i=1;i<=3;i++){scrollTo({top:y+i,behavior:'instant'});await new Promise(r=>requestAnimationFrame(r))}},+Y);await p.waitForTimeout(500);
await c.send('Tracing.end');await done;
fs.writeFileSync(out,JSON.stringify(ev));const n={};ev.forEach(e=>{const k=e.name+'|'+e.ph+'|'+e.cat;n[k]=(n[k]||0)+1});console.log(ev.length,await p.evaluate(()=>scrollY+' flat:'+(window.__tqFlat||'')));console.log(Object.entries(n).sort((a,b)=>b[1]-a[1]).slice(0,25).map(x=>x.join(' ')).join('\n'));await b.close()})();

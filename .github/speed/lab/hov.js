const {chromium}=require('/opt/npm-tools/node_modules/playwright');const [,,port,out]=process.argv;
(async()=>{const b=await chromium.launch({args:['--no-sandbox','--ignore-gpu-blocklist','--enable-unsafe-swiftshader']});const p=await (await b.newContext({viewport:{width:1512,height:827}})).newPage();
await p.addInitScript(()=>{for(const C of [window.WebGLRenderingContext,window.WebGL2RenderingContext]){const q=C.prototype.getParameter;C.prototype.getParameter=function(k){const v=q.call(this,k);return k===37446||k===7937?'ANGLE (Apple, ANGLE Metal Renderer: Apple M5, Unspecified Version)':v}}});
await p.route(/cal\.com|googletagmanager|google-analytics|clarity|lfeeder|linkedin/,r=>r.abort());await p.goto('http://127.0.0.1:'+port+'/?glass=full',{waitUntil:'load'});await p.waitForTimeout(6000);
await p.evaluate(()=>{const c=[...document.querySelectorAll('button')].find(x=>/necessary/i.test(x.textContent));c&&c.click()});
await p.evaluate(async()=>{for(let i=1;i<=6;i++){scrollTo({top:3700*i/6,behavior:'instant'});await new Promise(r=>requestAnimationFrame(r))}});await p.waitForTimeout(4500);
const st=()=>p.evaluate(()=>[...document.querySelectorAll('.crow.sl')].map((c,i)=>{const g=c.querySelector('.sl-glass'),r=g.getBoundingClientRect(),k=c.querySelector('.pic'),z=k&&k.getBoundingClientRect();return i+(c.classList.contains('on')?'ON':'')+' y'+Math.round(r.top)+' '+Math.round(r.width)+'x'+Math.round(r.height)+(k?' PIC@'+Math.round(z.top-r.top)+','+Math.round(z.height)+' o'+getComputedStyle(k).opacity.slice(0,4):' -')}).join(' | '));
console.log(await st());await p.mouse.move(700,560);for(const t of [100,400,700,1500,3000,4000]){await p.waitForTimeout(t);console.log('hover +'+t,await st())}
await p.mouse.move(700,760);for(const t of [100,400,700,1500,3000]){await p.waitForTimeout(t);console.log('next +'+t,await st())}
await b.close()})();

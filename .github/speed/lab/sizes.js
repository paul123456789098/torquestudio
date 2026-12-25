// the first screen and its exit in many windows: node sizes.js <port> <out>
const {chromium}=require('/opt/npm-tools/node_modules/playwright');const [,,port,out,only]=process.argv;
(async()=>{const b=await chromium.launch({args:['--no-sandbox','--ignore-gpu-blocklist','--enable-unsafe-swiftshader']});
for(const [W,H] of [[1280,680],[1366,640],[1440,1010],[1024,740],[900,700]].filter(x=>!only||only===x[0]+'')){const p=await (await b.newContext({viewport:{width:W,height:H}})).newPage();const er=[];p.on('pageerror',e=>er.push(String(e).slice(0,200)));
await p.addInitScript(()=>{/*IDLE*/window.requestIdleCallback=f=>setTimeout(()=>f({timeRemaining:()=>50,didTimeout:false}),0);for(const C of [window.WebGLRenderingContext,window.WebGL2RenderingContext]){const q=C.prototype.getParameter;C.prototype.getParameter=function(k){const v=q.call(this,k);return k===37446||k===7937?'ANGLE (Apple, ANGLE Metal Renderer: Apple M5, Unspecified Version)':v}}});
await p.route(/cal\.com|googletagmanager|google-analytics|clarity|lfeeder|linkedin/,r=>r.abort());await p.goto('http://127.0.0.1:'+port+'/?glass=full',{waitUntil:'load'});await p.waitForTimeout(4500);
await p.evaluate(()=>{const c=[...document.querySelectorAll('button')].find(x=>/necessary/i.test(x.textContent));c&&c.click()});await p.waitForTimeout(900);
for(const k of [0,.16,.3,.42]){const y=Math.round(H*k);await p.evaluate(async y=>{const a=scrollY;for(let i=1;i<=4;i++){scrollTo({top:a+(y-a)*i/4,behavior:'instant'});await new Promise(r=>requestAnimationFrame(r))}},y);await p.waitForTimeout(500);await p.screenshot({path:`${out}-${W}-${k}.png`})}
console.log(W+'x'+H,er.slice(0,3));await p.context().close()}await b.close()})();

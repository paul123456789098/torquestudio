const {chromium}=require('/opt/npm-tools/node_modules/playwright');const [,,port,out]=process.argv;
(async()=>{const b=await chromium.launch({args:['--no-sandbox','--ignore-gpu-blocklist','--enable-unsafe-swiftshader']});const p=await (await b.newContext({viewport:{width:1512,height:827}})).newPage();
await p.addInitScript(()=>{/*IDLE*/window.requestIdleCallback=f=>setTimeout(()=>f({timeRemaining:()=>50,didTimeout:false}),0);for(const C of [window.WebGLRenderingContext,window.WebGL2RenderingContext]){const q=C.prototype.getParameter;C.prototype.getParameter=function(k){const v=q.call(this,k);return k===37446||k===7937?'ANGLE (Apple, ANGLE Metal Renderer: Apple M5, Unspecified Version)':v}}});
await p.route(/cal\.com|googletagmanager|google-analytics|clarity|lfeeder|linkedin/,r=>r.abort());await p.goto('http://127.0.0.1:'+port+'/?glass=full',{waitUntil:'load'});await p.waitForTimeout(6000);
await p.evaluate(()=>{const c=[...document.querySelectorAll('button')].find(x=>/necessary/i.test(x.textContent));c&&c.click()});
await p.evaluate(async()=>{for(let i=1;i<=6;i++){scrollTo({top:3700*i/6,behavior:'instant'});await new Promise(r=>requestAnimationFrame(r))}});await p.waitForTimeout(4500);
const st=()=>p.evaluate(()=>['#nav','.hfr','.bgf','.hcv','.pv','.sl-glass','#main'].map(q=>{const e=document.querySelector(q);if(!e)return q+' none';const c=getComputedStyle(e);return q+' '+c.display+' '+c.visibility+' o'+c.opacity+' z'+c.zIndex+' h'+Math.round(e.getBoundingClientRect().height)}).join(' | ')+' pics '+document.querySelectorAll('.crow .pic canvas').length+' '+document.body.className);
console.log(await st());await p.mouse.move(700,560);await p.waitForTimeout(1500);await p.mouse.click(700,560);for(const t of [60,300,900,2000]){await p.waitForTimeout(t);console.log('open +'+t,await st())}
await p.keyboard.press('Escape');for(const t of [60,300,600,1500,3000]){await p.waitForTimeout(t);console.log('close +'+t,await st())}
await b.close()})();

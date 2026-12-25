// phone layout old/new: node phone.js <port> <out> [query]
const {chromium,devices}=require('/opt/npm-tools/node_modules/playwright');const [,,port,out,qs]=process.argv;
(async()=>{const b=await chromium.launch({args:['--no-sandbox','--ignore-gpu-blocklist','--enable-unsafe-swiftshader']});const cx=await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:2,isMobile:true,hasTouch:true,userAgent:devices['iPhone 14'].userAgent});const p=await cx.newPage();const er=[];p.on('pageerror',e=>er.push(String(e).slice(0,220)));
await p.addInitScript(()=>{/*IDLE*/window.requestIdleCallback=f=>setTimeout(()=>f({timeRemaining:()=>50,didTimeout:false}),0);for(const C of [window.WebGLRenderingContext,window.WebGL2RenderingContext]){const q=C.prototype.getParameter;C.prototype.getParameter=function(k){const v=q.call(this,k);return k===37446||k===7937?'Apple GPU':v}}});
await p.route(/cal\.com|googletagmanager|google-analytics|clarity|lfeeder|linkedin/,r=>r.abort());await p.goto('http://127.0.0.1:'+port+'/'+(qs||'?glass=full'),{waitUntil:'load'});await p.waitForTimeout(5000);
await p.evaluate(()=>{const c=[...document.querySelectorAll('button')].find(x=>/necessary/i.test(x.textContent));c&&c.click()});await p.waitForTimeout(500);
const H=await p.evaluate(()=>document.documentElement.scrollHeight);const ys=[0,300,700,1500,2600,3900,5200,6600,8000,9600,11200,12800];
for(const y of ys){if(y>H)break;await p.evaluate(async y=>{const a=scrollY;for(let i=1;i<=5;i++){scrollTo({top:a+(y-a)*i/5,behavior:'instant'});await new Promise(r=>requestAnimationFrame(r))}},y);await p.waitForTimeout(1300);await p.screenshot({path:`${out}-${y}.png`,scale:'css'})}
console.log(port,'H',H,'hz',await p.evaluate(()=>document.documentElement.className),'errors',er.slice(0,4));await b.close()})();

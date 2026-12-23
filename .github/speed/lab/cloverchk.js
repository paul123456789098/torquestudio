const {chromium}=require('/opt/npm-tools/node_modules/playwright');const fs=require('fs');fs.mkdirSync('/tmp/cl',{recursive:true});
(async()=>{for(const port of [8652,8651]){const b=await chromium.launch({args:['--no-sandbox','--disable-gpu']});const p=await (await b.newContext({viewport:{width:1300,height:760}})).newPage();
await p.addInitScript(()=>{const g=HTMLCanvasElement.prototype.getContext;HTMLCanvasElement.prototype.getContext=function(t,...r){return /webgl/.test(t)?null:g.call(this,t,...r)}});
await p.goto('http://127.0.0.1:'+port+'/lp/site/clover/',{waitUntil:'load'});await p.waitForTimeout(2500);console.log(port,(await p.evaluate(()=>getComputedStyle(document.querySelector('main>section')).transitionTimingFunction)).slice(0,60));
const H=await p.evaluate(()=>document.documentElement.scrollHeight-innerHeight);let k=0;for(let y=0;y<H;y+=1300){await p.evaluate(async y=>{const a=scrollY;for(let i=1;i<=12;i++){scrollTo({top:a+(y-a)*i/12,behavior:'instant'});await new Promise(r=>requestAnimationFrame(r))}},y);await p.waitForTimeout(2600);await p.screenshot({path:`/tmp/cl/${port}-${String(k++).padStart(2,'0')}.png`})}
await b.close()}})();

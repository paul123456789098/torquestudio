const {chromium}=require('/opt/npm-tools/node_modules/playwright');const [,,port,WH,tag]=process.argv;const [W,H]=WH.split('x').map(Number);
(async()=>{const b=await chromium.launch({args:['--no-sandbox']});const p=await (await b.newContext({viewport:{width:W,height:H},isMobile:W<800,hasTouch:W<800,deviceScaleFactor:1})).newPage();p.on('pageerror',e=>console.log('ERR',e.message.slice(0,100)));await p.route(/googletagmanager|google-analytics/,r=>r.abort());
await p.goto('http://127.0.0.1:'+port+'/obskura',{waitUntil:'load',timeout:60000});await p.waitForTimeout(3200);
const shot=n=>p.screenshot({path:`/home/claude/w/orch/at/${tag}-${n}.png`});
if(W<800){await p.tap('#mbtn');await p.waitForTimeout(1200);await shot('menu');await p.tap('#mbtn');await p.waitForTimeout(900)}
await p.tap?0:0;await p.click('#bagBtn');await p.waitForTimeout(1300);await shot('bag');await p.keyboard.press('Escape');await p.waitForTimeout(900);
await p.evaluate(()=>{location.hash='#nulla'});await p.waitForTimeout(400);
await p.evaluate(()=>{const a=document.querySelector('a.slide');a&&a.click()});await p.waitForTimeout(3000);await shot('pv');
await p.evaluate(()=>{const s=document.querySelector('.pv');s&&s.scrollTo&&s.scrollTo(0,500)});await p.waitForTimeout(700);await shot('pv2');
console.log(await p.evaluate(()=>JSON.stringify([...document.querySelectorAll('.pv,.pvbar,.bag,.mnav,.lb,.bar')].map(e=>{const r=e.getBoundingClientRect(),c=getComputedStyle(e);return [e.className,c.position,c.top,Math.round(r.top),Math.round(r.height),c.visibility]}))));await b.close()})().catch(e=>{console.log('FAIL',e.message.slice(0,200));process.exit(1)});

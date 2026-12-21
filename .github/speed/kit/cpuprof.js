// node cpuprof.js <url> <out.json> [--rest 60] [--scroll] [--phone] : CPU profile with the hero 3D switched on; no other traffic
let pw;try{pw=require('playwright')}catch(e){pw=require('/opt/npm-tools/node_modules/playwright')}const {chromium,devices}=pw;const fs=require('fs');
const A=process.argv.slice(2),opt=(k,d)=>{const i=A.indexOf('--'+k);return i<0?d:(A[i+1]&&!A[i+1].startsWith('--')?+A[i+1]:true)};
(async()=>{const b=await chromium.launch({args:['--no-sandbox','--ignore-gpu-blocklist','--enable-unsafe-swiftshader']});
const c=await b.newContext(opt('phone',false)?{...devices['iPhone 13']}:{viewport:{width:900,height:520}});const p=await c.newPage();const s=await c.newCDPSession(p);
await p.addInitScript(()=>{window.__TQGPU=1});
await s.send('Profiler.enable');await s.send('Profiler.setSamplingInterval',{interval:400});await s.send('Profiler.start');
await p.goto(A[0],{waitUntil:'load',timeout:120000});await p.waitForTimeout(opt('rest',60)*1000);
if(opt('scroll',false)){const H=await p.evaluate(()=>document.documentElement.scrollHeight);for(let y=0;y<H;y+=260){await p.mouse.wheel(0,260);await p.waitForTimeout(260)}}
const {profile}=await s.send('Profiler.stop');fs.writeFileSync(A[1],JSON.stringify(profile));await b.close();console.log('ok')})();

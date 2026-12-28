import { createRequire } from 'module';const require=createRequire('/opt/npm-tools/node_modules/');const { chromium } = require('playwright');import fs from 'fs';
// page.mjs prefix "s1,s2,..." [w h dpr] : positions in screens; draws one frame by hand at each
const [,,pre,list='0',w='1512',h='827',d='1',js='']=process.argv;
const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--allow-file-access-from-files']});
const p=await b.newPage({viewport:{width:+w,height:+h},deviceScaleFactor:+d});p.on('console',m=>{const t=m.text();if(!/GPU stall|GL Driver/.test(t))console.log(t.slice(0,600))});p.on('pageerror',e=>console.log('PAGEERR',(e.stack||e.message).slice(0,700)));
await p.addInitScript(()=>{window.__hold=true});await p.goto('file:///home/claude/vera/build/vera.html');await p.waitForFunction(()=>window.__v&&window.__v.secs.filter(s=>'S'in s).every(s=>s.ready),null,{timeout:200000}).catch(()=>console.log('not ready'));await p.waitForTimeout(300);
const need=await p.evaluate(()=>window.__v.body&&!window.__v.body.L1);if(need)await p.waitForFunction(()=>window.__v.body.L1,null,{timeout:200000}).catch(()=>{});
await p.evaluate(()=>window.__v.lay());if(js)console.log(JSON.stringify(await p.evaluate(js)));
if(process.env.ONLY)await p.evaluate(k=>{for(const s of window.__v.secs)if('S'in s&&!k.includes(s.el.id))s.ready=false},process.env.ONLY.split(','));
for(const s of list.split(',')){const t=Date.now();const sel=isNaN(+s);await p.evaluate(([s,sel,still])=>{const v=window.__v;let y;if(s==='end')y=document.documentElement.scrollHeight;else if(sel){const[q,o='0']=s.split('+');y=document.querySelector(q).getBoundingClientRect().top+scrollY+ +o*innerHeight}else y=+s*innerHeight;window.scrollTo(0,y);for(const x of v.secs)x.force=true;if(v.body)v.body.beat=null;const n=performance.now();if(window.__pre)window.__pre(v);v.step(n);for(let i=1;i<=still;i++)v.step(n+16*i)},[s,sel,+(process.env.STILL||1)]);
  await p.waitForTimeout(60);const u=await p.screenshot({type:'jpeg',quality:88,timeout:120000});fs.writeFileSync(`${pre}${s.replace(/[^\w.]/g,'_')}.jpg`,u);console.log(s,Date.now()-t+'ms')}
await b.close();

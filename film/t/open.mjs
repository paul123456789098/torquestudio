// the opening second by second and the first turn of the wheel: node t/open.mjs out W H t1 t2 ... (ms after the picture is live); wheel at WH ms
import { createRequire } from 'module';const require=createRequire('/opt/npm-tools/node_modules/');const { chromium } = require('playwright');
const [out,W,H,...T]=process.argv.slice(2),FILE=process.env.FILE||'/home/claude/vera/dist/film.html';
const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const c=await b.newContext({viewport:{width:+W,height:+H}});const p=await c.newPage();p.on('pageerror',e=>console.log('PAGEERR',e.message));
await p.addInitScript(()=>{window.__hold=1});await p.goto('file://'+FILE);await p.waitForFunction(()=>window.__v);await p.screenshot({path:out+'_poster.jpg',type:'jpeg',quality:88});
await p.evaluate(async()=>{const v=__v;window.__t=performance.now();for(let k=0;k<400&&!v.film.live;k++){window.__t+=16;v.step(window.__t,.0001);await new Promise(q=>setTimeout(q,20))}});let at=0;const WH=+(process.env.WH||1e9);
for(const t of T){await p.evaluate(async([a,b,WH])=>{const v=__v;for(let x=a;x<b;x+=16){window.__t+=16;if(x>WH)scrollTo(0,Math.min(innerHeight*.5,(x-WH)*.9));v.step(window.__t,.016);if(x%64<16)await new Promise(q=>setTimeout(q,4))}for(let i=0;i<30&&v.film.r.q.length;i++){await new Promise(q=>setTimeout(q,20));v.film.r.upload(4)}v.step(window.__t,.0001)},[at,+t,WH]);at=+t;await p.screenshot({path:`${out}_${t}.jpg`,type:'jpeg',quality:88})}
await b.close();

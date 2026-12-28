import { chromium } from '/opt/npm-tools/node_modules/playwright/index.mjs';
const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader','--no-sandbox']});
const p=await b.newPage({viewport:{width:1512,height:827}});p.on('pageerror',e=>console.log('PE',(e.stack||e.message).slice(0,900)));
await p.goto('http://localhost:8130/dev.html?manual=1',{waitUntil:'load'});await p.waitForFunction(()=>document.title==='ready',null,{timeout:60000});
console.log(await p.evaluate(()=>{const T=__tx;const o=[];for(const s of T.S){if(s.ready)continue;const a=performance.now();s.geo=[];s.pins=[];s.shapes=[];s.stat=[];s.def.build(s,T.V);const c=performance.now();s.prepped=1;const n=s.geo.reduce((q,g)=>q+g.c.length,0);o.push([s.id,'prep',(c-a).toFixed(0),'contours',n]);}
 return o.map(x=>x.join(' ')).join('\n');}));await b.close();

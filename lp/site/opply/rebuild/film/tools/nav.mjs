import { chromium } from '/opt/npm-tools/node_modules/playwright/index.mjs';
const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-gl=angle','--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader','--no-sandbox']}); const p=await b.newPage({viewport:{width:1100,height:602}}); p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto(process.argv[2]||'http://localhost:8130/dev2/index.html'); await p.waitForFunction('window.READY',null,{timeout:90000}); await p.waitForTimeout(800); let i=0;
for(const t of ['#brain','#steps','#facts','#customers','#demo']){ await p.evaluate(()=>OP.lenis.scrollTo(0,{immediate:true,force:true})); await p.waitForTimeout(1500); await p.click(`#nav a[href="${t}"]`); await p.waitForTimeout(6500); console.log(t,await p.evaluate(()=>(scrollY/innerHeight).toFixed(2)+' y '+OP.T.y.toFixed(2))); await p.screenshot({path:`shots/nav_${i++}.jpg`,type:'jpeg',quality:84}); }
await b.close();

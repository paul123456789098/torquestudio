// open a page, wait, report console errors / failed requests / whether each webgl canvas has pixels; save a screenshot
let pw;try{pw=require('playwright')}catch(e){pw=require('/opt/npm-tools/node_modules/playwright')}
const {chromium}=pw;const [,,url,shot,wait='9000',prof='desk']=process.argv;
(async()=>{const b=await chromium.launch({args:['--no-sandbox','--ignore-gpu-blocklist','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required']});
  const c=await b.newContext(prof==='phone'?{viewport:{width:390,height:844},isMobile:true,hasTouch:true,deviceScaleFactor:1}:{viewport:{width:1100,height:620}});const p=await c.newPage();const errs=[],bad=[];
  p.on('pageerror',e=>errs.push('pageerror: '+e.message.slice(0,200)));p.on('console',m=>{if(m.type()==='error')errs.push('console: '+m.text().slice(0,200))});
  p.on('requestfailed',r=>{if(/127\.0\.0\.1/.test(r.url()))bad.push('failed '+r.url().slice(-60))});p.on('response',r=>{if(r.status()>=400&&/127\.0\.0\.1/.test(r.url()))bad.push(r.status()+' '+r.url().slice(-60))});
  const t0=Date.now();await p.goto(url,{waitUntil:'load',timeout:120000}).catch(e=>errs.push('goto '+e.message.slice(0,80)));await p.waitForTimeout(+wait);
  const cv=await p.evaluate(()=>[...document.querySelectorAll('canvas')].map(c=>{const r=c.getBoundingClientRect();return {id:c.id||c.className,w:c.width,h:c.height,vis:r.width>0&&r.bottom>0&&r.top<innerHeight}}));
  if(shot)await p.screenshot({path:shot});console.log(url,'\n  errors:',errs.length?[...new Set(errs)].slice(0,6):'none','\n  bad requests:',bad.length?[...new Set(bad)].slice(0,6):'none','\n  canvases:',JSON.stringify(cv));await b.close()})();

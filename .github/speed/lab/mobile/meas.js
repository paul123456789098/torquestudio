const { chromium } = require('playwright');
(async()=>{ const [port,W,H,page,...sel]=process.argv.slice(2);
 const b=await chromium.launch({args:['--disable-gpu']}); const c=await b.newContext({viewport:{width:+W,height:+H},isMobile:+W<1000,hasTouch:+W<1000});
 const g=await c.newPage(); await g.goto(`http://127.0.0.1:${port}${page}`,{waitUntil:'domcontentloaded'}).catch(()=>{}); await g.waitForTimeout(3500);
 for(const s of sel) console.log(s, JSON.stringify(await g.evaluate(s=>[...document.querySelectorAll(s)].slice(0,4).map(e=>{const r=e.getBoundingClientRect(),q=getComputedStyle(e);return [Math.round(r.left),Math.round(r.top),Math.round(r.width),Math.round(r.height),q.transform.slice(0,50),q.fontSize]}),s)));
 await b.close();})();

const {chromium}=require('/opt/npm-tools/node_modules/playwright');
(async()=>{for(const port of [8652,8651]){const b=await chromium.launch({args:['--no-sandbox','--ignore-gpu-blocklist','--enable-unsafe-swiftshader']});const p=await (await b.newContext({viewport:{width:390,height:844},deviceScaleFactor:2,isMobile:true,hasTouch:true})).newPage();
await p.goto('http://127.0.0.1:'+port+'/lp/site/lucky/',{waitUntil:'load'});await p.waitForTimeout(9000);
for(const id of ['chips','chips2']){await p.evaluate(id=>document.getElementById(id).scrollIntoView({block:'center',behavior:'instant'}),id);await p.waitForTimeout(6000);
console.log(port,id,JSON.stringify(await p.evaluate(id=>{const t=document.getElementById(id),r=t.getBoundingClientRect(),b=t.nextElementSibling,q=b.getBoundingClientRect(),s=t.parentElement.getBoundingClientRect(),y=s.top;return{own:[t.width,t.height,r.top-y,r.left,r.width,r.height],shared:b.tagName==='CANVAS'?[b.width,b.height,q.top-y,q.left,q.width,q.height,b.style.cssText]:b.tagName,sec:[s.width,s.height]}},id)))}
await b.close()}})();

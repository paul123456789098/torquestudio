const {chromium}=require('/opt/npm-tools/node_modules/playwright');
(async()=>{const b=await chromium.launch({args:['--no-sandbox','--ignore-gpu-blocklist','--enable-unsafe-swiftshader']});const p=await (await b.newContext({viewport:{width:700,height:420}})).newPage();
p.on('console',m=>{const t=m.text();if(/FALL|rror/.test(t))console.log('LOG',t.slice(0,600))});p.on('pageerror',e=>console.log('ERR',e.message.slice(0,300)));
await p.route(/lamplight\.js/,async r=>{const q=await r.fetch();let s=await q.text();s=s.replace('.then(s=>tqUp(n,s)).catch(()=>mb.load(r,','.then(s=>tqUp(n,s)).catch(E=>(console.error("FALL",r,E&&E.stack||String(E)),mb).load(r,');await r.fulfill({response:q,body:s})});
await p.goto('http://127.0.0.1:8651/lamplight/?3d=1',{waitUntil:'commit'});await p.waitForTimeout(+process.argv[2]||20000);await b.close()})();

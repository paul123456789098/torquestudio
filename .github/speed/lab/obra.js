const {chromium}=require('/opt/npm-tools/node_modules/playwright');const fs=require('fs');fs.mkdirSync('/home/claude/w/orch/ob',{recursive:true});
(async()=>{const b=await chromium.launch({args:['--no-sandbox','--ignore-gpu-blocklist','--enable-unsafe-swiftshader']});
for(const [n,u] of [['base','http://127.0.0.1:8620'],['new','http://127.0.0.1:8621']]){const p=await b.newPage({viewport:{width:1100,height:620}});await p.goto(u+'/obra-gris.html',{waitUntil:'load',timeout:90000});await p.waitForTimeout(6000);
 const H=await p.evaluate(()=>document.documentElement.scrollHeight-innerHeight);
 for(const k of [1,2]){const y=Math.round(H*k/4);await p.evaluate(y=>scrollTo(0,y),y);for(const t of [3500,8000,14000]){await p.waitForTimeout(t);const s=await p.evaluate(()=>({last:FILM.last,req:FILM.lastReq,ok:FILM.ok,good:FILM.good}));await p.screenshot({path:`/home/claude/w/orch/ob/${n}-${k}-${t}.png`});console.log(n,'depth',k,'y',y,'after',t,JSON.stringify(s))}}await p.close()}
await b.close()})()

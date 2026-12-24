// what a page pulls: on arrival (10 s at the top) and by the end of a scroll: node weigh.js <port> <phone|desk> <page>...
const {chromium}=require('/opt/npm-tools/node_modules/playwright');const [,,port,prof,...pages]=process.argv;
(async()=>{for(const pg of pages){const b=await chromium.launch({args:['--no-sandbox','--ignore-gpu-blocklist','--enable-unsafe-swiftshader']});try{const cx=await b.newContext(prof==='phone'?{viewport:{width:390,height:844},deviceScaleFactor:2,isMobile:true,hasTouch:true}:{viewport:{width:1440,height:800}});const p=await cx.newPage();
const R=[];const t0=Date.now();const hook=async s=>{s.on('Network.requestWillBeSent',e=>{const u=e.request.url;if(/^http/.test(u))R[e.requestId]=R[R.push({id:e.requestId,u:u.replace(/^https?:\/\/[^/]*/,''),s:Date.now()-t0,b:0})-1]});s.on('Network.dataReceived',e=>{const q=R[e.requestId];if(q)q.b+=e.encodedDataLength});await s.send('Network.enable').catch(()=>{})};
const c=await cx.newCDPSession(p);await hook(c);p.on('frameattached',async f=>{try{const s=await cx.newCDPSession(f);await hook(s)}catch(e){}});
await p.route(/cal\.com|googletagmanager|google-analytics|clarity|lfeeder|linkedin/,r=>r.abort());
await p.goto('http://127.0.0.1:'+port+pg,{waitUntil:'commit',timeout:60000});await new Promise(r=>setTimeout(r,10000));const sum=()=>R.reduce((a,q)=>a+q.b,0)/1e6;const a=sum(),na=R.length;
await Promise.race([p.evaluate(()=>new Promise(r=>{let n=0;const t=setInterval(()=>{const H=document.documentElement.scrollHeight-innerHeight;n++;scrollTo({top:H*n/24,behavior:'instant'});if(n>=24){clearInterval(t);setTimeout(r,2500)}},350)})).catch(()=>{}),new Promise(r=>setTimeout(r,26000))]);
const top=R.slice().sort((x,y)=>y.b-x.b).slice(0,4).map(q=>q.u.slice(-30)+' '+(q.b/1e6).toFixed(1)).join(', ');
console.log(pg.padEnd(26),'top '+a.toFixed(1)+' MB / '+na,' whole '+sum().toFixed(1)+' MB / '+R.length,' | '+top)}catch(e){console.log(pg,'ERR',String(e).slice(0,100))}await b.close()}})();

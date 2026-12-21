// when each model / environment file is asked for and when it has arrived (4g, phone).  node netorder.js <url> [ms]
let pw;try{pw=require('playwright')}catch(e){pw=require('/opt/npm-tools/node_modules/playwright')}
const {chromium}=pw;const [,,url,ms='15000']=process.argv;
(async()=>{const b=await chromium.launch({args:['--no-sandbox','--ignore-gpu-blocklist','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required']});
  const c=await b.newContext({viewport:{width:390,height:844},isMobile:true,hasTouch:true,deviceScaleFactor:1});const p=await c.newPage();const cdp=await c.newCDPSession(p);await cdp.send('Network.enable');
  await cdp.send('Network.emulateNetworkConditions',{offline:false,downloadThroughput:9e6/8,uploadThroughput:9e6/8,latency:85});
  const R=new Map();let t0=0;
  cdp.on('Network.requestWillBeSent',e=>{if(!t0)t0=e.timestamp;R.set(e.requestId,{u:e.request.url.replace(/^https?:\/\/[^/]+/,'').slice(-44),s:e.timestamp-t0,pri:e.request.initialPriority,type:e.type})});
  cdp.on('Network.loadingFinished',e=>{const r=R.get(e.requestId);if(r){r.e=e.timestamp-t0;r.kb=Math.round(e.encodedDataLength/1024)}});
  await p.goto(url,{waitUntil:'commit',timeout:120000}).catch(()=>{});await p.waitForTimeout(+ms);
  const paint=await p.evaluate(()=>{const e=performance.getEntriesByName('first-contentful-paint')[0];return e?Math.round(e.startTime):null}).catch(()=>null);
  console.log(url,' first paint',paint,'ms');
  for(const r of [...R.values()].filter(r=>/\.(glb|bin|hdr|exr|mp4|js)$|\/$/.test(r.u)||r.kb>150).sort((a,b)=>a.s-b.s))console.log('  ',String(Math.round(r.s*1000)).padStart(6),'->',String(r.e?Math.round(r.e*1000):'  ...').padStart(6),'ms',String(r.kb??'?').padStart(5),'KB',(r.pri||'').padEnd(8),r.type.padEnd(8),r.u);
  await b.close()})();

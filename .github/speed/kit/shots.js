// screenshots of a page at N depths (and what webgl canvases are on screen there).  node shots.js <url> <outprefix> [phone|desk] [n=4] [wait=6000]
let pw;try{pw=require('playwright')}catch(e){pw=require('/opt/npm-tools/node_modules/playwright')}
const {chromium}=pw;const [,,url,out,prof='desk',n='4',wait='6000']=process.argv;
(async()=>{const b=await chromium.launch({args:['--no-sandbox','--ignore-gpu-blocklist','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required']});
  const c=await b.newContext(prof==='phone'?{viewport:{width:390,height:844},isMobile:true,hasTouch:true,deviceScaleFactor:1}:{viewport:{width:1100,height:620}});const p=await c.newPage();const errs=[];
  p.on('pageerror',e=>errs.push('pageerror: '+e.message.slice(0,160)));p.on('console',m=>{if(m.type()==='error'&&!/ERR_TUNNEL|net::ERR_FAILED/.test(m.text()))errs.push('console: '+m.text().slice(0,160))});
  await p.goto(url,{waitUntil:'load',timeout:120000}).catch(e=>errs.push('goto '+e.message.slice(0,80)));await p.waitForTimeout(+wait);
  const H=await p.evaluate(()=>Math.max(0,document.documentElement.scrollHeight-innerHeight));
  for(let k=0;k<+n;k++){const y=Math.round(H*k/Math.max(1,(+n-1)));await p.evaluate(y=>{try{window.lenis&&window.lenis.scrollTo(y,{immediate:true,force:true})}catch(e){}scrollTo(0,y)},y);await p.waitForTimeout(k?3500:500);
    const cv=await p.evaluate(()=>[...document.querySelectorAll('canvas')].map(c=>{const r=c.getBoundingClientRect(),s=getComputedStyle(c);return (c.id||c.className||'canvas')+':'+(r.width>0&&r.bottom>0&&r.top<innerHeight&&s.visibility!=='hidden'&&s.display!=='none'&&+s.opacity>0?'on-screen':'off')+'/'+s.position}).join(' '));
    await p.screenshot({path:`${out}-${prof}-${k}.png`,timeout:90000}).catch(e=>errs.push('shot '+k+' failed'));console.log(`  @${y}: ${cv}`)}
  console.log(url,'errors:',errs.length?[...new Set(errs)].slice(0,5):'none');await b.close()})();

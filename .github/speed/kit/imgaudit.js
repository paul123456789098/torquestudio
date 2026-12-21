// For every <img> of a page: bytes, natural size, largest size it is ever laid out at (phone at 3x and desktop at 2x), how far below the first screen it sits, lazy or not.
//   node imgaudit.js <url> [--json out.json]
let pw;try{pw=require('playwright')}catch(e){pw=require('/opt/npm-tools/node_modules/playwright')}
const {chromium}=pw;const fs=require('fs');const url=process.argv[2];const jo=process.argv.indexOf('--json');
(async()=>{const b=await chromium.launch({args:['--no-sandbox','--ignore-gpu-blocklist','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required']});const res={};
  for(const prof of [{n:'phone',o:{viewport:{width:390,height:844},isMobile:true,hasTouch:true,deviceScaleFactor:1},need:3},{n:'desk',o:{viewport:{width:1440,height:900}},need:2}]){
    const c=await b.newContext(prof.o),p=await c.newPage();const sizes={};
    p.on('response',async r=>{try{const u=r.url();if(/\.(webp|avif|jpe?g|png|gif|svg)(\?|$)/i.test(u)){const h=r.headers();sizes[u]=+(h['content-length']||0)||(await r.body()).length}}catch(e){}});
    await p.goto(url,{waitUntil:'load',timeout:120000}).catch(()=>{});await p.waitForTimeout(2500);
    const early=new Set(Object.keys(sizes));
    // walk the page so lazy images load and every layout is seen
    const H=await p.evaluate(()=>document.documentElement.scrollHeight);const seen={};
    const snap=async()=>{const l=await p.evaluate(()=>[...document.images].map(i=>{const r=i.getBoundingClientRect();return {src:i.currentSrc||i.src,nw:i.naturalWidth,nh:i.naturalHeight,w:r.width,h:r.height,top:r.top+scrollY,lazy:i.loading==='lazy',fit:getComputedStyle(i).objectFit}}));
      for(const i of l){if(!i.src||i.src.startsWith('data:'))continue;const s=seen[i.src]||(seen[i.src]={...i,w:0,h:0});s.w=Math.max(s.w,i.w);s.h=Math.max(s.h,i.h);s.nw=Math.max(s.nw,i.nw);s.nh=Math.max(s.nh,i.nh);s.top=Math.min(s.top,i.top)}};
    await snap();for(let y=0;y<=H;y+=600){await p.evaluate(y=>{try{window.lenis&&window.lenis.scrollTo(y,{immediate:true,force:true})}catch(e){}scrollTo(0,y)},y);await p.waitForTimeout(120);await snap()}
    await p.waitForTimeout(800);await snap();
    res[prof.n]={vh:prof.o.viewport.height,need:prof.need,imgs:Object.values(seen).map(i=>({...i,bytes:sizes[i.src]||0,early:early.has(i.src)})),other:Object.entries(sizes).filter(([u])=>!seen[u]).map(([u,n])=>({src:u,bytes:n,early:early.has(u)}))};await c.close()}
  await b.close();
  const name=u=>u.split('/').slice(-2).join('/');const rows=[];
  for(const i of res.desk.imgs){const ph=res.phone.imgs.find(x=>x.src===i.src)||{w:0,h:0};
    const needW=Math.max(i.w*2,ph.w*3),needH=Math.max(i.h*2,ph.h*3);const over=i.nw&&needW?Math.min(i.nw/needW,i.nh/needH):0;
    rows.push({f:name(i.src),kb:Math.round(i.bytes/1024),nat:i.nw+'x'+i.nh,desk:Math.round(i.w)+'x'+Math.round(i.h),phone:Math.round(ph.w)+'x'+Math.round(ph.h),over:+over.toFixed(2),top:Math.round(i.top),lazy:i.lazy,early:i.early,earlyPhone:!!(res.phone.imgs.find(x=>x.src===i.src)||{}).early})}
  rows.sort((a,b)=>b.kb-a.kb);
  console.log(url);console.log('  KB   natural      desktop     phone      x-needed  top    lazy early(d/p) file');
  for(const r of rows.slice(0,40))console.log(String(r.kb).padStart(5),r.nat.padEnd(12),r.desk.padEnd(11),r.phone.padEnd(10),String(r.over).padStart(6),String(r.top).padStart(7),r.lazy?'lazy':'  - ',(r.early?'D':'-')+(r.earlyPhone?'P':'-'),r.f);
  const tot=a=>Math.round(a.reduce((s,x)=>s+x.bytes,0)/1024);
  console.log(`  <img>: ${res.desk.imgs.length}, ${tot(res.desk.imgs)} KB · loaded before any scroll: desktop ${tot(res.desk.imgs.filter(i=>i.early))} KB, phone ${tot(res.phone.imgs.filter(i=>i.early))} KB · of that below 2 screens: desktop ${tot(res.desk.imgs.filter(i=>i.early&&i.top>2*900))} KB, phone ${tot(res.phone.imgs.filter(i=>i.early&&i.top>2*844))} KB`);
  console.log(`  other image requests (css backgrounds, textures): desktop ${res.desk.other.length}, ${tot(res.desk.other)} KB; biggest: ${res.desk.other.sort((a,b)=>b.bytes-a.bytes).slice(0,6).map(o=>name(o.src)+' '+Math.round(o.bytes/1024)).join(', ')}`);
  if(jo>0)fs.writeFileSync(process.argv[jo+1],JSON.stringify({res,rows},null,1))})();

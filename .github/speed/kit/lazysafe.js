// which <img> of a page can be made lazy without any visible change: its box does not depend on the file (same size and place with images blocked),
// it sits more than 1.5 screens below the top on phone and desktop, and it is inside the screen's width (not parked in a carousel or marquee).
//   node lazysafe.js <url> -> JSON {src:[...]} on stdout
let pw;try{pw=require('playwright')}catch(e){pw=require('/opt/npm-tools/node_modules/playwright')}
const {chromium}=pw;const url=process.argv[2];
(async()=>{const b=await chromium.launch({args:['--no-sandbox','--ignore-gpu-blocklist','--enable-unsafe-swiftshader']});const verdict={};
  for(const o of [{viewport:{width:390,height:844},isMobile:true,hasTouch:true,deviceScaleFactor:1},{viewport:{width:1440,height:900}}]){const snap={};
    for(const block of [true,false]){const c=await b.newContext(o),p=await c.newPage();if(block)await p.route(/\.(webp|avif|jpe?g|png)(\?|$)/i,r=>r.request().resourceType()==='image'?r.abort():r.continue());
      await p.goto(url,{waitUntil:'load',timeout:120000}).catch(()=>{});await p.waitForTimeout(block?5000:7000);
      snap[block]=await p.evaluate(()=>({H:document.documentElement.scrollHeight,imgs:[...document.images].map(i=>{const r=i.getBoundingClientRect();return {src:i.getAttribute('src')||'',lazy:i.loading==='lazy',w:Math.round(r.width),h:Math.round(r.height),top:Math.round(r.top+scrollY),left:Math.round(r.left),vw:innerWidth,vh:innerHeight}})}));await c.close()}
    const A=snap[true],B=snap[false];
    B.imgs.forEach((i,k)=>{const a=A.imgs[k];if(!i.src||i.src.startsWith('data:'))return;const v=verdict[i.src]||(verdict[i.src]={ok:true,why:[]});
      const no=w=>{v.ok=false;v.why.push(w)};if(i.lazy)return no('already');if(!a||a.src!==i.src)return no('order');
      if(Math.abs(a.w-i.w)>1||Math.abs(a.h-i.h)>1||Math.abs(a.top-i.top)>2)no('box depends on file');if(A.H!==B.H)no('page height depends on images');
      if(i.top<1.5*i.vh)no('near first screen');if(i.left<-4||i.left+i.w>i.vw+4)no('outside screen width');if(i.w<2||i.h<2)no('hidden')})}
  await b.close();const ok=Object.entries(verdict).filter(([s,v])=>v.ok).map(([s])=>s);
  console.error(url,'lazy-safe',ok.length,'of',Object.keys(verdict).length,'· reasons kept eager:',JSON.stringify(Object.values(verdict).filter(v=>!v.ok).reduce((m,v)=>{for(const w of new Set(v.why))m[w]=(m[w]||0)+1;return m},{})));
  console.log(JSON.stringify(ok))})();

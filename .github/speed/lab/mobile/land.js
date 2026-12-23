// which fixed/absolute things and headings collide when the phone lies on its side
const { chromium } = require('playwright');
(async()=>{
  const [port,...pages]=process.argv.slice(2);
  const b=await chromium.launch({args:['--disable-gpu']});
  for(const p of pages){
    const c=await b.newContext({viewport:{width:844,height:340},deviceScaleFactor:1,isMobile:true,hasTouch:true,userAgent:'Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1'});
    const g=await c.newPage();
    try{ await g.goto(`http://127.0.0.1:${port}${p}`,{waitUntil:'domcontentloaded',timeout:30000}); }catch(e){}
    await g.waitForTimeout(3500);
    const r=await g.evaluate(()=>{
      const out=[]; const vis=e=>{const s=getComputedStyle(e);return s.visibility!=='hidden'&&s.display!=='none'&&+s.opacity>.05};
      const h=document.querySelector('h1'); const hb=h&&h.getBoundingClientRect();
      const name=e=>e.tagName.toLowerCase()+(e.id?'#'+e.id:'')+(typeof e.className==='string'&&e.className?'.'+e.className.trim().split(/\s+/).slice(0,2).join('.'):'');
      if(hb) out.push('h1 '+name(h)+' y '+Math.round(hb.top)+'..'+Math.round(hb.bottom)+' parent '+name(h.parentElement));
      for(const e of document.querySelectorAll('body *')){
        const s=getComputedStyle(e); if(s.position!=='fixed') continue; const r=e.getBoundingClientRect();
        if(!vis(e)) continue;
        const kids=[...e.querySelectorAll('*')].map(k=>k.getBoundingClientRect()).filter(q=>q.height>0);
        const low=Math.max(r.bottom,...kids.map(q=>q.bottom));
        out.push('fixed '+name(e)+' y '+Math.round(r.top)+'..'+Math.round(r.bottom)+(low>r.bottom+2?' content to '+Math.round(low):'')+' z '+s.zIndex);
      }
      return out.slice(0,14);
    });
    console.log('\n== '+p); r.forEach(x=>console.log('  '+x));
    await c.close();
  }
  await b.close();
})();

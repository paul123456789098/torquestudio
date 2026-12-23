// is the layout the same in two builds? every element's box, two ports, one width
const {chromium}=require('/opt/npm-tools/node_modules/playwright');
(async()=>{const [,,A,B,W,H,...pages]=process.argv;
 const b=await chromium.launch({args:['--no-sandbox','--disable-gpu']});
 const take=async(port,p)=>{const c=await b.newContext({viewport:{width:+W,height:+H},deviceScaleFactor:1});const g=await c.newPage();const err=[];g.on('pageerror',e=>err.push(e.message.slice(0,120)));
  await g.route(/cal\.com|googletagmanager|google-analytics|\.glb|\.mp4|\.webm/,r=>r.abort());
  await g.addInitScript(()=>{try{localStorage.setItem('tq_consent2','no')}catch(e){} HTMLCanvasElement.prototype.getContext=(o=>function(t,...a){return /webgl/.test(t)?null:o.call(this,t,...a)})(HTMLCanvasElement.prototype.getContext)});
  await g.goto(`http://127.0.0.1:${port}${p}`,{waitUntil:'load',timeout:60000}).catch(()=>{});
  await g.evaluate(()=>document.fonts.ready); await g.waitForTimeout(+process.env.WAITMS||3500);
  const r=await g.evaluate(()=>{const o=[];const seen={};for(const e of document.querySelectorAll('body *')){if(/^(SCRIPT|STYLE|BR|SOURCE|LINK|NOSCRIPT)$/.test(e.tagName)||e.closest('svg')&&e.tagName!=='svg'||e.closest('#tqMenu'))continue;
    const k0=e.tagName.toLowerCase()+(e.id?'#'+e.id:'')+(typeof e.className==='string'&&e.className?'.'+e.className.trim().split(/\s+/).slice(0,2).join('.'):'');seen[k0]=(seen[k0]||0)+1;
    const w=e.offsetWidth,h=e.offsetHeight;let x=0,y=0,n=e;while(n&&n.offsetParent!==undefined&&n){x+=n.offsetLeft||0;y+=n.offsetTop||0;n=n.offsetParent}
    o.push([k0+'/'+seen[k0],Math.round(x),Math.round(y),w,h,getComputedStyle(e).fontSize])}return {o,H:document.documentElement.scrollHeight}});
  await c.close();return {...r,err}};
 for(const p of pages){const a=await take(A,p),z=await take(B,p);const m=new Map(a.o.map(r=>[r[0],r]));let diff=[],n=0;
  for(const r of z.o){const q=m.get(r[0]);if(!q){diff.push('new '+r[0]);continue}n++;const d=[1,2,3,4].some(i=>Math.abs(q[i]-r[i])>1)||q[5]!==r[5];if(d)diff.push(r[0]+' '+q.slice(1).join(',')+' → '+r.slice(1).join(','))}
  const zs=new Set(z.o.map(r=>r[0]));for(const r of a.o)if(!zs.has(r[0]))diff.push('gone '+r[0]);
  console.log(`${W} ${p} boxes ${n} differ ${diff.length} height ${a.H}/${z.H}`+(z.err.length?' ERR '+z.err[0]:''));diff.slice(0,5).forEach(d=>console.log('     '+d.slice(0,170)))}
 await b.close();process.exit(0)})().catch(e=>{console.log('FAIL',e.message.slice(0,200));process.exit(1)});

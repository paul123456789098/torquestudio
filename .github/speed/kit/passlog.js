// node passlog.js <url> [--secs 60] [--w 1512 --h 771] [--canvas heroLogo3d] [--phone] [--y 0] : what one WebGL canvas draws per frame, pass by pass; prints each distinct frame shape with how often it occurs
let pw;try{pw=require('playwright')}catch(e){pw=require('/opt/npm-tools/node_modules/playwright')}const {chromium,devices}=pw;
const A=process.argv.slice(2),opt=(k,d)=>{const i=A.indexOf('--'+k);return i<0?d:(A[i+1]&&!A[i+1].startsWith('--')?A[i+1]:true)};
(async()=>{const b=await chromium.launch({args:['--no-sandbox','--ignore-gpu-blocklist','--enable-unsafe-swiftshader']});
 const c=await b.newContext(opt('phone',false)?{...devices['iPhone 13']}:{viewport:{width:+opt('w',1100),height:+opt('h',620)}});const p=await c.newPage();p.on('pageerror',e=>console.log('pageerror',e.message.slice(0,140)));
 await p.addInitScript(()=>{window.__TQGPU=1;const S=window.__ps={frames:{},order:[],cur:null};
  const P=WebGL2RenderingContext.prototype;const id=new WeakMap();let n=0;const nm=o=>{if(!o)return 'screen';if(!id.has(o))id.set(o,'f'+(++n));return id.get(o)};
  const st=new WeakMap();const G=gl=>{let s=st.get(gl);if(!s){s={fb:null,vp:[0,0,0,0],tb:{},tex:new WeakMap(),att:new WeakMap(),rb:null,rbs:new WeakMap(),cur:null};st.set(gl,s)}return s};
  const w=(k,f)=>{const o=P[k];P[k]=function(){f(this,arguments);return o.apply(this,arguments)}};
  const cv=gl=>gl.canvas&&gl.canvas.tagName?(gl.canvas.id||'anon'):'off';
  const pass=(gl)=>{const s=G(gl);if(!s.cur){s.cur={cv:cv(gl),t:nm(s.fb),vp:s.vp.slice(2).join('x'),cl:0,dr:0,tri:0,bl:0};(S.cur||(S.cur=[])).push(s.cur)}return s.cur};
  w('bindFramebuffer',(gl,a)=>{const s=G(gl);if(a[0]!==gl.READ_FRAMEBUFFER){s.fb=a[1];s.cur=null}});
  w('viewport',(gl,a)=>{const s=G(gl);const v=[a[0],a[1],a[2],a[3]];if(v.join()!==s.vp.join()){s.vp=v;if(s.cur&&(s.cur.dr||s.cur.cl))s.cur=null;else if(s.cur)s.cur.vp=v.slice(2).join('x')}});
  w('clear',(gl)=>{pass(gl).cl++});
  w('blitFramebuffer',(gl,a)=>{(S.cur||(S.cur=[])).push({cv:cv(gl),t:'BLIT',vp:(a[2]-a[0])+'x'+(a[3]-a[1]),cl:0,dr:0,tri:0,bl:1})});
  w('generateMipmap',(gl)=>{(S.cur||(S.cur=[])).push({cv:cv(gl),t:'MIPS',vp:'',cl:0,dr:0,tri:0,bl:1})});
  w('drawElements',(gl,a)=>{const q=pass(gl);q.dr++;q.tri+=a[1]/3});w('drawArrays',(gl,a)=>{const q=pass(gl);q.dr++;q.tri+=a[2]/3});w('drawElementsInstanced',(gl,a)=>{const q=pass(gl);q.dr++;q.tri+=a[1]/3*a[4]});w('drawArraysInstanced',(gl,a)=>{const q=pass(gl);q.dr++;q.tri+=a[2]/3*a[3]});
  const r=window.requestAnimationFrame;let last=0;window.requestAnimationFrame=function(f){return r.call(window,function(t){if(t!==last){last=t;const L=S.cur;S.cur=null;if(L&&L.length){const by={};for(const q of L){(by[q.cv]=by[q.cv]||[]).push(q)}for(const k in by){const sig=k+' :: '+by[k].map(q=>q.t+' '+q.vp+(q.cl?' c'+q.cl:'')+(q.dr?' d'+q.dr+' '+Math.round(q.tri/1000)+'k':'')).join(' | ');const e=S.frames[sig]||(S.frames[sig]={n:0,first:Math.round(performance.now()),last:0});e.n++;e.last=Math.round(performance.now())}}}return f(t)})}});
 await p.goto(A[0],{waitUntil:'load',timeout:120000});const y=+opt('y',0);if(y){await p.waitForTimeout(6000);await p.evaluate(v=>scrollTo(0,v),y)}
 await p.waitForTimeout(+opt('secs',60)*1000);
 const F=await p.evaluate(()=>window.__ps.frames);const want=opt('canvas','');
 const E=Object.entries(F).filter(([k])=>!want||k.startsWith(want)).sort((a,b)=>a[1].first-b[1].first);
 for(const [k,v] of E)if(v.n>=+opt('min',3))console.log('n'+v.n,'t'+Math.round(v.first/1000)+'-'+Math.round(v.last/1000)+'s',k.slice(0,+opt('len',900)));
 await b.close()})();

// node work.js <url> [--wait 25] [--w 1280 --h 720] : what GPU-facing work the page does, when, at which scroll position, inside a frame or not
let pw;try{pw=require('playwright')}catch(e){pw=require('/opt/npm-tools/node_modules/playwright')}const {chromium,devices}=pw;
const A=process.argv.slice(2),url=A[0],opt=(k,d)=>{const i=A.indexOf('--'+k);return i>=0?+A[i+1]:d};
(async()=>{const b=await chromium.launch({args:['--no-sandbox','--ignore-gpu-blocklist','--enable-unsafe-swiftshader']});
 const c=await b.newContext({viewport:{width:opt('w',1280),height:opt('h',720)}});const p=await c.newPage();const errs=[];p.on('pageerror',e=>errs.push(e.message.slice(0,140)));
 await p.addInitScript(()=>{if(self!==top)return;window.__TQGPU=1;const L=window.__wl=[];let inRaf=0,lastScroll=-1e9,n=0;const ids=new WeakMap();
  addEventListener('scroll',()=>{lastScroll=performance.now()},{passive:true,capture:true});
  const r=window.requestAnimationFrame;window.requestAnimationFrame=function(f){return r.call(window,function(t){inRaf++;try{return f(t)}finally{inRaf--}})};
  const ev=(k,d)=>L.push({k,d,t:Math.round(performance.now()),y:Math.round(scrollY),raf:inRaf?1:0,sc:performance.now()-lastScroll<300?1:0});
  const cn=c=>c&&c.tagName?(c.id?'#'+c.id:'.'+String(c.getAttribute('class')||'').split(' ')[0])+' '+c.width+'x'+c.height+(c.isConnected?'':' detached'):'offscreen';
  const gc=HTMLCanvasElement.prototype.getContext;HTMLCanvasElement.prototype.getContext=function(t){const first=!this.__ctx;this.__ctx=1;const t0=performance.now();const v=gc.apply(this,arguments);if(first)ev('ctx '+t,cn(this)+' '+Math.round(performance.now()-t0)+'ms');return v};
  for(const P of [window.WebGL2RenderingContext&&WebGL2RenderingContext.prototype,window.WebGLRenderingContext&&WebGLRenderingContext.prototype]){if(!P)continue;
   const ty=(gl,pr)=>{let t='?';try{for(const s of gl.getAttachedShaders(pr)||[]){const src=gl.getShaderSource(s)||'';const m=src.match(/#define SHADER_TYPE (\w+)/);if(m)t=m[1];else if(t==='?')t='raw'+src.length}}catch(e){}return t};
   const lk=P.linkProgram;P.linkProgram=function(pr){ids.set(pr,++n);ev('link',cn(this.canvas)+' p'+n+' '+ty(this,pr));return lk.call(this,pr)};
   const g=P.getProgramParameter;P.getProgramParameter=function(pr,q){const v=g.call(this,pr,q);if(q===0x8B86)ev('firstuse',cn(this.canvas)+' p'+ids.get(pr));return v};
   for(const nm of ['texImage2D','texSubImage2D','texStorage2D','texImage3D','texSubImage3D','texStorage3D','compressedTexImage2D','compressedTexSubImage2D']){const f=P[nm];if(!f)continue;P[nm]=function(){let w=0,h=0;const a=arguments,s=a[a.length-1];if(s&&typeof s==='object'&&('videoWidth' in s||'naturalWidth' in s||'width' in s)&&!ArrayBuffer.isView(s)){w=s.videoWidth||s.naturalWidth||s.width;h=s.videoHeight||s.naturalHeight||s.height}else if(nm==='texStorage2D'){w=a[3];h=a[4]}else if(nm==='texStorage3D'){w=a[3];h=a[4]*a[5]}else if(nm==='texImage2D'&&a.length>=9){w=a[3];h=a[4]}else if(nm==='texSubImage2D'&&a.length>=9){w=a[4];h=a[5]}else if(nm==='texSubImage3D'){w=a[5];h=a[6]*a[7]}else if(nm.startsWith('compressed')){w=nm==='compressedTexImage2D'?a[3]:a[4];h=nm==='compressedTexImage2D'?a[4]:a[5]}
     const t0=performance.now();const v=f.apply(this,a);if(w*h>=600*600)ev(nm,cn(this.canvas)+' '+w+'x'+h+' '+Math.round(performance.now()-t0)+'ms');return v}}}
  const td=HTMLCanvasElement.prototype.toDataURL;HTMLCanvasElement.prototype.toDataURL=function(){ev('toDataURL',cn(this));return td.apply(this,arguments)};
  const gi=CanvasRenderingContext2D.prototype.getImageData;CanvasRenderingContext2D.prototype.getImageData=function(x,y,w,h){if(w*h>=200*200)ev('getImageData',cn(this.canvas)+' '+w+'x'+h);return gi.apply(this,arguments)};
  const pl=HTMLMediaElement.prototype.play;HTMLMediaElement.prototype.play=function(){if(this.paused)ev('play',(this.currentSrc||this.src||'').split('/').pop().slice(0,40)+' '+this.videoWidth+'x'+this.videoHeight);return pl.apply(this,arguments)};
  new MutationObserver(ms=>{for(const m of ms)for(const nd of m.addedNodes)if(nd.tagName==='IFRAME'||nd.tagName==='VIDEO'||nd.tagName==='CANVAS')ev('add '+nd.tagName,(nd.src||nd.id||nd.className||'').toString().split('/').slice(-3).join('/').slice(0,60))}).observe(document,{childList:true,subtree:true});
  new MutationObserver(ms=>{for(const m of ms)if(m.target.tagName==='IFRAME')ev('iframe src',(m.target.getAttribute('src')||'').slice(0,60))}).observe(document,{attributes:true,attributeFilter:['src'],subtree:true});
 });
 await p.goto(url,{waitUntil:'load',timeout:120000});await p.waitForTimeout(opt('wait',25)*1000);
 const t1=await p.evaluate(()=>{window.__wl.push({k:'=== scroll starts',d:'',t:Math.round(performance.now()),y:0,raf:0,sc:0});return 1});
 const H=await p.evaluate(()=>document.documentElement.scrollHeight);
 for(let y=0;y<H;y+=240){await p.mouse.wheel(0,240);await p.waitForTimeout(350)}
 await p.waitForTimeout(4000);
 const L=await p.evaluate(()=>window.__wl);
 console.log('page height',H,'events',L.length,'errors',JSON.stringify(errs));
 for(const e of L)console.log(String(e.t).padStart(6),'y'+String(e.y).padStart(6),e.raf?'FRAME':'     ',e.sc?'scroll':'      ',e.k,e.d);
 await b.close()})();

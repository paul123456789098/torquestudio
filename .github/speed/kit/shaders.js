// node shaders.js <url> [seconds=70] [--scroll] : which shaders are compiled (linkProgram) or used for the first time INSIDE an animation frame. Both should be 0 after the page has started:
// a link or a first use inside a frame waits for the GPU process and is felt as a freeze. For each one: when, on which canvas, which three.js material, who called.
let pw;try{pw=require('playwright')}catch(e){pw=require('/opt/npm-tools/node_modules/playwright')}const {chromium,devices}=pw;
const url=process.argv[2],secs=+(process.argv[3]||70)||70,SCROLL=process.argv.includes('--scroll');
(async()=>{const b=await chromium.launch({args:['--no-sandbox','--ignore-gpu-blocklist','--enable-unsafe-swiftshader']});
 const c=await b.newContext({viewport:{width:1100,height:620}});const p=await c.newPage();p.on('pageerror',e=>console.log('pageerror',e.message.slice(0,160)));
 await p.addInitScript(()=>{window.__TQGPU=1;const L=window.__ll=[];let inRaf=0,n=0;const ids=new WeakMap();const r=window.requestAnimationFrame;window.requestAnimationFrame=function(f){return r.call(window,function(t){inRaf++;try{return f(t)}finally{inRaf--}})};
  const P=WebGL2RenderingContext.prototype,g=P.getProgramParameter,lk=P.linkProgram;
  const ty=(gl,pr)=>{let t='?';try{for(const s of gl.getAttachedShaders(pr)||[]){const src=gl.getShaderSource(s)||'';const m=src.match(/#define SHADER_TYPE (\w+)/);if(m)t=m[1]}}catch(e){}return t};
  P.linkProgram=function(pr){ids.set(pr,++n);L.push({st:inRaf?(new Error().stack||'').split('\n').slice(2,12).map(x=>(x.match(/at (\S+)/)||[])[1]).filter(Boolean).join('<'):'',k:'link',id:n,t:Math.round(performance.now()),raf:inRaf?1:0,cv:(this.canvas&&this.canvas.id)||'off',ty:ty(this,pr)});return lk.call(this,pr)};
  P.getProgramParameter=function(pr,q){const v=g.call(this,pr,q);if(q===0x8B86)L.push({k:'use',id:ids.get(pr),t:Math.round(performance.now()),raf:inRaf?1:0,cv:(this.canvas&&this.canvas.id)||'off'});return v}});
 await p.goto(url,{waitUntil:'load',timeout:120000});
  await p.waitForTimeout(secs*1000);if(SCROLL){const H=await p.evaluate(()=>document.documentElement.scrollHeight);for(let y=0;y<H;y+=300){await p.mouse.wheel(0,300);await p.waitForTimeout(350)}}
 const L=await p.evaluate(()=>window.__ll);const link=new Map(L.filter(e=>e.k==='link').map(e=>[e.id,e]));
 const lr=L.filter(e=>e.k==='link'&&e.raf),ur=L.filter(e=>e.k==='use'&&e.raf);
 console.log('programs linked:',link.size,'| linked inside a frame:',lr.length,'| first used inside a frame:',ur.length,'of',L.filter(e=>e.k==='use').length);
 for(const e of lr)console.log('  LINK in frame t',e.t,e.cv,e.ty,'|',e.st);
 for(const e of ur.slice(0,6)){const l=link.get(e.id)||{};console.log('  use in frame t',e.t,'prog',e.id,l.ty,'linked at',l.t,l.raf?'(in frame)':'(ahead)','gap ms',e.t-l.t)}
 await b.close()})();

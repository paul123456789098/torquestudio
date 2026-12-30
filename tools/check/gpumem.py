# gpumem.py url W H dsf [phone]: every graphics allocation of the page, by size, plus canvases and bitmaps kept in memory
import asyncio, sys, json
from playwright.async_api import async_playwright
HOOK = r'''
(()=>{ const P=WebGL2RenderingContext.prototype, M=window.__mem={tex:new Map(),rb:new Map(),buf:new Map(),peak:0,cur:0,log:[]}; let act=0; const bound={}; const now=()=>{let s=0;for(const v of M.tex.values())s+=v.b;for(const v of M.rb.values())s+=v.b;for(const v of M.buf.values())s+=v.b;M.cur=s;if(s>M.peak)M.peak=s;};
const B={RGBA8:4,SRGB8_ALPHA8:4,R8:1,RG8:2,RGB8:4,RGBA16F:8,R16F:2,RG16F:4,RGBA32F:16,R32F:4,DEPTH_COMPONENT24:4,DEPTH24_STENCIL8:4,DEPTH_COMPONENT16:2,RGBA32UI:16,RGBA16UI:8,R11F_G11F_B10F:4,RGB10_A2:4}; const name={}; for(const k in B)name[P[k]]=B[k]; name[P.RGBA]=4;name[P.RED]=1;name[P.RGB]=4;
const wrap=(f,fn)=>{const o=P[f];P[f]=function(...a){const r=o.apply(this,a);try{fn.call(this,a,r)}catch(e){}return r}};
const tb=(gl,t)=>gl.getParameter({[gl.TEXTURE_2D]:gl.TEXTURE_BINDING_2D,[gl.TEXTURE_2D_ARRAY]:gl.TEXTURE_BINDING_2D_ARRAY,[gl.TEXTURE_CUBE_MAP]:gl.TEXTURE_BINDING_CUBE_MAP,[gl.TEXTURE_3D]:gl.TEXTURE_BINDING_3D}[t]);
wrap('texStorage2D',function([t,l,f,w,h]){const x=tb(this,t);let b=0;for(let i=0;i<l;i++)b+=Math.max(1,w>>i)*Math.max(1,h>>i)*(name[f]||4);M.tex.set(x,{w,h,l,f,b,k:'tex'});now()});
wrap('texStorage3D',function([t,l,f,w,h,d]){const x=tb(this,t);let b=0;for(let i=0;i<l;i++)b+=Math.max(1,w>>i)*Math.max(1,h>>i)*d*(name[f]||4);M.tex.set(x,{w,h,d,l,f,b,k:'arr'});now()});
wrap('texImage2D',function(a){const[t,l,f]=a;const x=tb(this,t);let w,h;if(a.length>=9){w=a[3];h=a[4]}else{const s=a[5];w=s.width;h=s.height}const q=M.tex.get(x);if(l===0){M.tex.set(x,{w,h,l:1,f,b:w*h*(name[f]||4),k:'img'})}else if(q){q.l++;q.b+=w*h*(name[f]||4)}now()});
wrap('generateMipmap',function([t]){const x=tb(this,t),q=M.tex.get(x);if(q&&q.k==='img'&&q.l===1){q.b=Math.round(q.b*1.3333);q.l=99}now()});
wrap('renderbufferStorageMultisample',function([t,s,f,w,h]){const x=this.getParameter(this.RENDERBUFFER_BINDING);M.rb.set(x,{w,h,s,f,b:w*h*(name[f]||4)*Math.max(1,s),k:'rb'});now()});
wrap('renderbufferStorage',function([t,f,w,h]){const x=this.getParameter(this.RENDERBUFFER_BINDING);M.rb.set(x,{w,h,s:1,f,b:w*h*(name[f]||4),k:'rb'});now()});
wrap('bufferData',function(a){const t=a[0];const x=this.getParameter(t===this.ELEMENT_ARRAY_BUFFER?this.ELEMENT_ARRAY_BUFFER_BINDING:t===this.UNIFORM_BUFFER?this.UNIFORM_BUFFER_BINDING:this.ARRAY_BUFFER_BINDING);const n=typeof a[1]==='number'?a[1]:a[1].byteLength;M.buf.set(x,{b:n,k:'buf'});now()});
wrap('deleteTexture',function([x]){M.tex.delete(x);now()});wrap('deleteRenderbuffer',function([x]){M.rb.delete(x);now()});wrap('deleteBuffer',function([x]){M.buf.delete(x);now()});
const OC=window.OffscreenCanvas;M.cv=[];window.OffscreenCanvas=new Proxy(OC,{construct(T,a){const c=new T(...a);M.cv.push(new WeakRef(c));return c}}); const cib=window.createImageBitmap;M.bm=[];window.createImageBitmap=async(...a)=>{const b=await cib(...a);M.bm.push(new WeakRef(b));return b};
M.sum=()=>{const mb=x=>+(x/1048576).toFixed(1);const T=[...M.tex.values()].sort((a,b)=>b.b-a.b),R=[...M.rb.values()].sort((a,b)=>b.b-a.b);let bs=0;for(const v of M.buf.values())bs+=v.b;const cv=M.cv.map(r=>r.deref()).filter(Boolean),bm=M.bm.map(r=>r.deref()).filter(Boolean).filter(b=>b.width);return{total:mb(M.cur),peak:mb(M.peak),tex:mb(T.reduce((s,v)=>s+v.b,0)),rb:mb(R.reduce((s,v)=>s+v.b,0)),buf:mb(bs),top:T.slice(0,40).map(v=>`${v.w}x${v.h}${v.d?'x'+v.d:''} f${v.f} L${v.l} ${mb(v.b)}`),rbs:R.map(v=>`${v.w}x${v.h}x${v.s} ${mb(v.b)}`),canvas:mb(cv.reduce((s,c)=>s+c.width*c.height*4,0)),canv:cv.filter(c=>c.width*c.height>200000).map(c=>c.width+'x'+c.height),bitmaps:mb(bm.reduce((s,c)=>s+c.width*c.height*4,0)),bms:bm.map(c=>c.width+'x'+c.height)}};
})();'''
async def main(url,W,H,d,phone):
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--js-flags=--expose-gc'])
        c=await b.new_context(viewport=dict(width=W,height=H),device_scale_factor=d,**(dict(is_mobile=True,has_touch=True) if phone else {})); g=await c.new_page(); g.set_default_timeout(900000)
        g.on('pageerror',lambda e: print('E',str(e)[:600])); g.on('console',lambda m: print('C',m.text[:300]) if 'GPU stall' not in m.text and m.type in('error','warning') else None)
        await g.add_init_script(HOOK); await g.goto(url,wait_until='load'); await g.evaluate('app.boot'); await g.wait_for_function('!app.todo',timeout=600000); await g.wait_for_timeout(500); await g.evaluate('gc&&gc()'); await g.wait_for_timeout(300)
        r=await g.evaluate('({m:__mem.sum(),marks:app.marks,heap:Math.round(performance.memory.usedJSHeapSize/1048576)})'); print(json.dumps(r,indent=0))
        await b.close()
a=sys.argv; asyncio.run(main(a[1],int(a[2]),int(a[3]),float(a[4]),len(a)>5))

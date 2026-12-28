// how close each kind of edge smoothing comes to the ideal picture (16 shifted renders averaged): node aaq.js <kind,kind> 
const hx=require('./hx.js');const fs=require('fs');const kinds=(process.argv[2]||'1').split(',').map(Number);const OUT='/home/claude/w/tmp/aa';fs.mkdirSync(OUT,{recursive:true});
const FX=fs.readFileSync(__dirname+'/fxaa.glsl','utf8');
(async()=>{const p=await hx({w:1512,h:827,dpr:2,extra:[['at.render(Wi,fn),o&&o.post&&o.post(At,xi)','X']].slice(1)});
 await p.waitForFunction(()=>window.__X&&window.TQ&&TQ.looks,{timeout:170000});
 for(const k of kinds){const r=await p.evaluate(async([k,FX])=>{const X=__X,at=X.at,g=at.getContext();if(!window.__set){window.__set=1;try{TQ.need(k)}catch(e){}}
   TQ.need(k);for(let i=0;i<900&&X.Ye[k].stub;i++)await new Promise(r=>setTimeout(r,200));window.__MANUAL=1;window.__glc=null;await new Promise(r=>setTimeout(r,500));
   let mode='skip';window.__R=()=>{};TQ.go(k,1);TQ.step(1/20,60);
   const W=at.domElement.width,H=at.domElement.height;const grab=()=>{const b=new Uint8Array(W*H*4);g.readPixels(0,0,W,H,g.RGBA,g.UNSIGNED_BYTE,b);return b};
   const RT=X.Ye&&at.constructor;const out={};
   // MSAA: the page as it is
   let shot=null;window.__R=()=>{at.render(X.Wi,X.fn);shot=grab()};TQ.step(0,1);out.ms=shot;
   // reference: 16 shifted renders; one of them without a shift, without smoothing is not possible on this canvas, so the shifts carry it
   const acc=new Float32Array(W*H*3);const J=[];for(let a=0;a<4;a++)for(let b=0;b<4;b++)J.push([(a+.5)/4-.5,(b+.5)/4-.5]);
   for(const[jx,jy]of J){X.fn.setViewOffset(W,H,jx,jy,W,H);window.__R=()=>{at.shadowMap.needsUpdate=true;at.render(X.Wi,X.fn);shot=grab()};TQ.step(0,1);for(let i=0,j=0;i<shot.length;i+=4,j+=3){acc[j]+=shot[i];acc[j+1]+=shot[i+1];acc[j+2]+=shot[i+2]}}
   X.fn.clearViewOffset();{const rt=new X.RT(W,H,{samples:0,stencilBuffer:true,resolveDepthBuffer:false});rt.isXRRenderTarget=true;rt.texture.colorSpace='srgb';rt.texture.internalFormat='RGBA8';window.__R=()=>{at.shadowMap.needsUpdate=true;at.setRenderTarget(rt);at.render(X.Wi,X.fn);const b=new Uint8Array(W*H*4);g.readPixels(0,0,W,H,g.RGBA,g.UNSIGNED_BYTE,b);out.na=b;out.err=g.getError();at.setRenderTarget(null)};TQ.step(0,1);rt.dispose()}const ref=new Uint8Array(W*H*4);for(let i=0,j=0;i<ref.length;i+=4,j+=3){ref[i]=acc[j]/16+.5;ref[i+1]=acc[j+1]/16+.5;ref[i+2]=acc[j+2]/16+.5;ref[i+3]=255}out.ref=ref;
   const enc=b=>{const c=document.createElement('canvas');c.width=W;c.height=H;const x=c.getContext('2d');const d=x.createImageData(W,H);for(let y=0;y<H;y++)d.data.set(b.subarray((H-1-y)*W*4,(H-y)*W*4),y*W*4);for(let i=3;i<d.data.length;i+=4)d.data[i]=255;x.putImageData(d,0,0);return c.toDataURL('image/png')};
   return{W,H,err:out.err,ms:enc(out.ms),ref:enc(out.ref),na:enc(out.na)}},[k,FX]);
  for(const n of['ms','ref','na'])fs.writeFileSync(`${OUT}/${k}_${n}.png`,Buffer.from(r[n].split(',')[1],'base64'));console.log('kind',k,r.W,r.H,'gl error',r.err)}
 console.log('errs',p.errs.slice(0,3));await p.browser_.close()})().catch(e=>{console.log(String(e).slice(0,600));process.exit(1)});

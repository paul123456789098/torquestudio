// the lab: takes the light of one frame, gives back the finished picture, made by the page's own shader
import {init,gl,tex,fbo,target,use,bind} from './gl.js';
import {Look,T,A} from './look.js';
import {cam,cu,beams,artTex,NONE,LC,LAMP} from './scene.js';
const cv=document.createElement('canvas'); init(cv); const look=new Look(); let art=null; const tx={};
const g=async n=>(await fetch('/in/'+n,{cache:'no-store'})).arrayBuffer();
function up(k,w,h,b,f){ const key=k+w; const t=tx[key]??=tex(w,h,{fmt:f}); gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D,t); gl.pixelStorei(gl.UNPACK_ALIGNMENT,1); if(f==='r32f') gl.texSubImage2D(gl.TEXTURE_2D,0,0,0,w,h,gl.RED,gl.FLOAT,new Float32Array(b)); else gl.texSubImage2D(gl.TEXTURE_2D,0,0,0,w,h,gl.RGBA,gl.HALF_FLOAT,new Uint16Array(b)); return t }
window.bake=async function(o){ art??=await artTex(async n=>{ const b=await (await fetch('/raw/g_'+n+'.avif')).blob(); return createImageBitmap(b,{colorSpaceConversion:'none',premultiplyAlpha:'none'}) });
  const w=o.w,h=o.h,z=up('z',o.zw,o.zh,await g(o.n+'.z'),'r32f'); const L=[]; for(const k of o.layers) L.push(up(k,w,h,await g(o.n+'.'+k),'rgba16f')); const wh=o.white?up('white',w,h,await g(o.n+'.white'),'rgba16f'):L[0], sk=o.skin?up('skin',w,h,await g(o.n+'.skin'),'rgba16f'):L[0];
  const c=cam(o.cam),a=o.cam.turn*Math.PI/180; const G=new Float32Array(15).fill(1); (o.gain||[]).forEach((x,i)=>G.set(x,i*3));
  const nz=tx.nz??=fbo(tex(120,68,{fmt:'r16f',mag:gl.NEAREST,min:gl.NEAREST})); look.pass(look.p.near,nz,{t:T(z),uWay:-1}); const u={...NONE,...cu('uS',c),...cu('uT',c),tZ:T(z),tNz:T(nz),t0:T(L[0]),t1:T(L[1]||L[0]),t2:T(L[2]||L[0]),t3:T(L[3]||L[0]),t4:T(L[4]||L[0]),tSkin:T(sk),tWhite:T(wh),tF0:T(L[0]),tArm:T(L[0]),tArt:A(art),uLod:0,uG:G,uN:L.length,uTh:o.cam.th,uTurn:[Math.cos(a),Math.sin(a)],uSkin:o.skin?1:0,...beams(o.beams||[]),uLeak:NONE.uLeak.map(v=>v*(o.leak??1))};
  look.air(u,o.mist||0); const key='out'+o.ow; const f=tx[key]??=fbo(tex(o.ow,o.oh,{fmt:'rgba16f'})); look.place({...u,uFit:[1,1],uOff:[0,0]},f); target(f); const px=new Uint16Array(o.ow*o.oh*4); gl.readPixels(0,0,o.ow,o.oh,gl.RGBA,gl.HALF_FLOAT,px); const e=gl.getError(); await fetch('/out/'+o.n,{method:'POST',body:px}); return e };
window.ready=1;

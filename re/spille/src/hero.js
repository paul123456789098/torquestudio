import * as THREE from 'three';
import {G,U,V2,V3,V4,T1,roots,scene,aoScene,lights,clamp,lerp,ss,damp,Q} from './core.js'; import {mat,mesh} from './mats.js'; import {model,tex,svg,ctex,json} from './assets.js'; import {slab} from './geo.js';
export const COL={yel:[1,.52,.012],org:[1,.24,.012],red:[1,.05,.03],cya:[.10,.62,1],pur:[.55,.20,1],grn:[0,.72,.42],wht:[1,.82,.60]};
export const label=(w,h,ppc,f)=>{const c=document.createElement('canvas');c.width=Math.round(w*ppc);c.height=Math.round(h*ppc);const x=c.getContext('2d');x.scale(ppc,ppc);f(x);const t=ctex(c);t.premultiplyAlpha=true;return t};
export const ART={};
// the wall machine: 78 x 58 cm of teak, printed glass, three reels
export async function buildMachine({open=0}={}){
  const [A,ao,meta]=await Promise.all([model('machine'),tex('out/machine_ao.png',{clamp:1}),json('gen/main.json')]); const g=new THREE.Group(), body=new THREE.Group(); g.add(body); const E=A.extra;
  const ppc=+(Q.ppc||36); const [art,ids,reels]=await Promise.all([svg('gen/main_art.svg',Math.round(74*ppc),Math.round(39.2*ppc)),svg('gen/main_ids.svg',592,314,{hard:1}),svg('gen/reels.svg',1024,2560)]);
  {const x=art.getContext('2d');x.globalCompositeOperation='destination-out';x.setTransform(art.width/74,0,0,art.height/39.2,0,0);x.fillStyle='#000';for(const h of meta.holes||[]){x.beginPath();x.roundRect(h[0],h[1],h[2],h[3],h[4]||.8);x.fill()} x.setTransform(1,0,0,1,0,0);x.globalCompositeOperation='source-over'} ART.main=art;ART.reels=reels; const tArt=ctex(art,{aniso:8}),tIds=ctex(ids,{near:1,mip:false}),tReel=ctex(reels,{repeat:1}); tReel.wrapS=THREE.ClampToEdgeWrapping; const lampD=new Float32Array(256*2*4); meta.lamps.forEach((l,i)=>lampD.set(l.slice(0,4),(i+1)*4)); const tLamp=new THREE.DataTexture(lampD,256,2,THREE.RGBAFormat,THREE.FloatType); tLamp.needsUpdate=true; const cells=meta.lamps.map(l=>l[4]);
  const gr=E.glass.z,gh=gr[1]-gr[0],rect=V4(-37,(gr[0]+gr[1])/2-39.2/2,74,39.2); const gm=mat('glass',{body:'glass',trans:true,u:{tArt,tIds,tLamp,uRect:rect,uGI:.42,uArt:V2(74,39.2),uOn:1,uBk:0,uBkX:0,uEm:V3(1,.80,.56).multiplyScalar(2.4)}});
  // what the lit glass throws on its frame: a tiny copy of the picture
  const gc=document.createElement('canvas'); gc.width=64;gc.height=32; const gx=gc.getContext('2d'); gx.fillStyle='#1a2a66';gx.fillRect(0,0,64,32);gx.translate(0,32);gx.scale(1,-1);gx.drawImage(art,0,0,64,32); const tGlow=ctex(gc); const glow={uGlowR:V4(rect.x,rect.y,rect.z,rect.w),uGlowK:V3(.55,19.3,0),tGlow};
  const S=E.slope,sy=S.A[1]+S.d[1]*S.s, capR=(x,w,h)=>V4(x,sy,w,h*Math.abs(S.d[1]));
  const word=(s,w,h,px)=>label(w,h,46,x=>{x.fillStyle='#000';x.font=`800 ${px}px Albert Sans`;x.textAlign='center';x.textBaseline='middle';x.letterSpacing='0.03px';x.fillText(s,w/2,h/2+.06)});
  const cons=label(73.9,13,34,x=>{ x.fillStyle='#0a2f8f'; x.font='800 1.35px Albert Sans'; x.textAlign='center';  });
  const D={tAO:ao}, M={}; const m=(n,o)=>M[n]||(M[n]=mat(n,{...o,u:{...D,...glow,...(o.u||{})}}));
  const mats={teak:m('teak',{def:{TEAK:1},u:{uPar:V4(.12,.31,0,0),uGlowK:V3(0,0,0)}}),ply:m('ply',{def:{PLY:1}}),alu:m('alu',{def:{ALU:1}}),chrome:m('chrome',{def:{CHROME:1}}),black:m('black',{def:{BLACK:1}}),rim:m('rim',{def:{BLACK:1},u:{uCol:V3(1.4,1.4,1.4)}}),console:m('console',{def:{ALU:1,DECAL:1},u:{tDecal:cons,uDecalR:V4(-36.95,13,73.9,-13)}})};
  const LC=[COL.cya,COL.cya,COL.cya,COL.org,COL.yel], GC=[COL.grn,COL.yel,COL.cya,COL.pur,COL.org]; const lens=[],globes=[],rl=[]; const o={g,body,cells,lampD,tLamp,gm,lens,globes,reel:rl,A,mats};
  for(const p in A.parts) for(const k in A.parts[p]){ const geo=A.parts[p][k]; let mt=mats[k];
    if(k==='lens'){ const i=+p[1],x=E.btn[i]; mt=mat('lens'+i,{def:{LENS:1,DECAL:1},u:{...D,uCol:V3(...LC[i]),uPar:V4(x,sy,i===4?2.6:2.7,.9),tDecal:word(['HOLD','HOLD','HOLD','NUDGE','START'][i],i===4?5.6:5.6,2,i===3?1.12:i===4?1.22:1.4),uDecalR:capR(x-[0,0,.05,.16,.36][i],5.6,2).add(V4(0,.18,0,0))}}); const q=mesh(geo,mt); q.userData.b=i; lens.push(q); body.add(q); continue }
    if(k==='globe'){ const i=+p[1]; mt=mat('globe'+i,{def:{GLOBE:1},u:{...D,uCol:V3(...GC[i]),uPar:V4(0,0,0,1.6)}}); const q=mesh(geo,mt); q.userData.c=GC[i]; q.userData.p=E.globes[i]; globes.push(q); body.add(q); continue }
    if(k==='reel'){ const i=+p[4]; mt=mat('reel'+i,{def:{REEL:1},u:{tMap:tReel,uPar:V4(i,2.15,0,E.reel.x[i]),uDecalR:V4(E.reel.z,0,1,1),uEm:V3(1,.86,.66).multiplyScalar(2.3)}}); mt.side=THREE.DoubleSide; const q=mesh(geo,mt,{cast:false}); rl.push(q); body.add(q); continue }
    if(k==='vfd'){ const c=document.createElement('canvas'); c.width=596;c.height=188; o.vfdC=c; o.vfdT=ctex(c); mt=mat('vfd',{def:{VFD:1},u:{...D,tMap:o.vfdT,uDecalR:V4(E.vfd[0]-7.45,sy-2.35*Math.abs(S.d[1]),14.9,4.7*Math.abs(S.d[1])),uEm:V3(.35,2.6,2.1)}}); o.vfdM=mt; }
    body.add(mesh(geo,mt)); }
  const pg=slab(74-.1,gh-.05,.7,[2.7,2.7,.4,.4],.09,{n:8,m:2}); pg.translate(0,(gr[0]+gr[1])/2,-E.glass.y-.7); const pane=mesh(pg,gm,{cast:!open}); pane.renderOrder=5; body.add(pane); o.pane=pane;
  o.say=(a,b)=>{ const x=o.vfdC.getContext('2d'); x.fillStyle='#000';x.fillRect(0,0,596,188); x.fillStyle='#fff'; x.textBaseline='middle'; let f=92; x.font=`800 ${f}px Albert Sans`; const w=x.measureText(a).width+(b?x.measureText(b).width+34:0); if(w>540){f*=540/w;x.font=`800 ${f}px Albert Sans`} x.textAlign='left'; x.fillText(a,28,98); if(b){x.textAlign='right';x.fillText(b,568,98)} o.vfdT.needsUpdate=true }; o.say('KREDIT','100');
  o.lamp=(i,c,k)=>{ const j=(256+i+1)*4; lampD[j]=c[0]*k;lampD[j+1]=c[1]*k;lampD[j+2]=c[2]*k;lampD[j+3]=k };
  o.all=(k=1)=>{ cells.forEach((n,i)=>o.lamp(i,[1,.82,.58],(n==='logo'?1.7:n==='frame'?1.9:2.6)*k)); tLamp.needsUpdate=true }; o.all(1);
  o.box=new THREE.Box3(V3(-39.5,-34,0),V3(39.5,39,28)); return o }

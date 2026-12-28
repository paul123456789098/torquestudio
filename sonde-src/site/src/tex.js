// embedded pictures -> textures
import * as THREE from 'three'; import { b64 } from './util.js'; import { G } from './hw.js'; import LR from './lroom.json'; import { ROOM } from './mats.js';
export async function img(id){ const el=document.getElementById('a-'+id); if(!el)return null; const i=new Image(); i.src='data:image/webp;base64,'+el.textContent.trim(); await i.decode(); el.remove(); return i }
export async function tex(id,{rep=false,srgb=false,mips=true,aniso=4,filter}={}){ const i=await img(id); if(!i)return null; const t=new THREE.Texture(i); t.wrapS=t.wrapT=rep?THREE.RepeatWrapping:THREE.ClampToEdgeWrapping; t.colorSpace=srgb?THREE.SRGBColorSpace:THREE.NoColorSpace; t.generateMipmaps=mips; t.minFilter=mips?THREE.LinearMipmapLinearFilter:THREE.LinearFilter; t.magFilter=THREE.LinearFilter; t.anisotropy=aniso; t.needsUpdate=true; return t }
export async function surfaces(){
  const D={dP:'dpaint',dM:'dmetal',dL:'dlinen',dS:'dplaster',dO:'doak',dW:'dwool',tCr:'dcrease'};
  await Promise.all([...Object.entries(D).map(async([k,n])=>{G[k].value=await tex(n,{rep:true,aniso:8})}),(async()=>{G.uEnvA.value=await tex('envn',{mips:false})})(),(async()=>{G.uEnvB.value=await tex('envd',{mips:false})})(),(async()=>{G.tN.value=await tex('lnight',{mips:false})})(),(async()=>{G.tO.value=await tex('lout',{mips:false})})(),(async()=>{G.tH.value=await tex('lhall',{mips:false})})(),(async()=>{G.tP.value=await tex('lpage',{mips:true})||white()})()]);
}
export const white=()=>{const t=new THREE.DataTexture(new Uint8Array([190,190,190,255]),1,1);t.needsUpdate=true;return t};

/** light of the bedroom, one map per object and lamp. The sky light of the room exists twice: with the sleeper in bed and with the bed left open */
const SKY={}; export const roomLight=()=>Promise.all(Object.entries(LR).map(async([k,mx])=>{ const [o,l]=k.split('.'),r=ROOM[o]; if(!r)return; const t=await tex('r_'+o+'_'+l); if(!t)return; if(l==='lamp')r.tRa.value=t; else if(l==='sun'){r.tRc.value=t;r.uRm.value.z=mx} else { (SKY[o]||={})[l==='skyn'?'n':'d']=[t,mx]; if(l==='sky'){r.tRb.value=t;r.uRm.value.y=mx} } }));
export const nightSky=n=>{ for(const o in SKY){ const v=SKY[o][n?'n':'d']||SKY[o].d,r=ROOM[o]; r.tRb.value=v[0]; r.uRm.value.y=v[1] } };
export const black=()=>{const t=new THREE.DataTexture(new Uint8Array([0,0,0,255]),1,1);t.needsUpdate=true;return t};

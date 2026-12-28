// small print on the hardware: the time scale on the sides of the units and the plate on the case
import * as THREE from 'three'; import { PRT,TAGT } from './mats.js';
export const PW=150,PH=92; const K=10,W=1600,H=1100;
/** the tag on the key, 23 x 42 mm */
function tag(){ const cv=document.createElement('canvas'); cv.width=460; cv.height=840; const c=cv.getContext('2d'); c.fillStyle='#000'; c.fillRect(0,0,460,840); c.fillStyle='#fff'; c.textBaseline='alphabetic'; c.letterSpacing='-3px'; c.font='640 138px SG'; c.fillText('Night',46,640); c.fillText('shift',46,768); const t=new THREE.CanvasTexture(cv); t.colorSpace=THREE.NoColorSpace; t.anisotropy=4; TAGT.value=t }
export async function print(){
  await Promise.all(['500 40px SG','640 40px SG'].map(f=>document.fonts.load(f,'Sonde'))); const cv=document.createElement('canvas'); cv.width=W; cv.height=H; const c=cv.getContext('2d'); c.fillStyle='#000'; c.fillRect(0,0,W,H); c.fillStyle='#fff'; c.textBaseline='alphabetic';
  // the plate, 150 x 92 mm
  c.letterSpacing='-6px'; c.font='640 215px SG'; c.fillText('Sonde',105,250); c.letterSpacing='0px'; c.font='560 92px SG'; c.textAlign='right'; c.fillText('18U',PW*K-110,250); c.textAlign='left';
  c.fillRect(110,318,PW*K-220,7); c.font='500 92px SG'; [['Runs','9 services'],['Sleeps','1 person']].forEach(([a,b],i)=>{ c.fillText(a,108,458+i*122); c.fillText(b,520,458+i*122) }); c.font='640 104px SG'; c.fillText('Do not wake before 07:30.',108,790);
  // seconds, 24 x 12 mm each
  c.font='620 132px SG'; for(let i=1;i<6;i++)c.fillText(i+' s',(i-1)*300+8,PH*K+138);
  const t=new THREE.CanvasTexture(cv); t.colorSpace=THREE.NoColorSpace; t.anisotropy=8; t.generateMipmaps=true; t.minFilter=THREE.LinearMipmapLinearFilter; PRT.value=t; tag() }

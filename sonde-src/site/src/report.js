// the morning report, printed on the bedroom wall
import * as THREE from 'three'; import { REPT } from './mats.js';
export const ROWS=[['03:14:08','p99 latency on checkout-api crosses 800 ms.'],['03:14:09','Incident #218 opened. The page is held.'],['03:14:21','Slow traces meet at ledger-db, waiting for connections.'],['03:14:30','Cause found: deploy #4127 set pool_size from 40 to 4.'],['03:14:40','Rolled back to deploy #4126 under the night policy.'],['03:14:51','Latency under objective. Incident closed.']];
const W=3040,H=840;
export async function print(){
  await Promise.all(['500 40px SG','600 40px SG'].map(f=>document.fonts.load(f,'Sonde'))); const cv=document.createElement('canvas'); cv.width=W; cv.height=H; const c=cv.getContext('2d'); c.fillStyle='#000'; c.fillRect(0,0,W,H); c.fillStyle='#fff'; c.textBaseline='alphabetic';
  c.letterSpacing='-6px'; c.font='540 178px SG'; c.fillText('07:30. Here is what happened',300,200); c.fillText('while you slept.',300,368); c.letterSpacing='0px';
  const cw=(W-600)/6; ROWS.forEach(([t,s],i)=>{ const x=304+i*cw; c.font='600 58px SG'; c.fillText(t,x,548); c.font='460 40px SG'; let l='',y=612; for(const q of s.split(' ')){ const n=l?l+' '+q:q; if(c.measureText(n).width>cw-44&&l){c.fillText(l,x,y);y+=52;l=q}else l=n } c.fillText(l,x,y) });
  const t=new THREE.CanvasTexture(cv); t.colorSpace=THREE.NoColorSpace; t.anisotropy=8; t.generateMipmaps=true; t.minFilter=THREE.LinearMipmapLinearFilter; REPT.value=t }

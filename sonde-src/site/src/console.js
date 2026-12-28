// the console slides out, the screen stands up, three lines get typed
import * as THREE from 'three'; import { U,view } from './gl.js'; import { PART } from './parts.js'; import { $,$$,clamp,lerp,ss,damp } from './util.js';
export const uLcd={value:null},uLcdOn={value:0}; const W=2048,H=1204; let B,cv,cx,tex,last='',open=0,typed=0,copied=-1,ct=0; const OUT=290;
export const CMD=['helm repo add sonde https://charts.sonde.example','helm install sonde sonde/agent --set key=$SONDE_KEY','sonde watch checkout-api --objective p99=800ms --rollback night'],SAY=['Added.','Running on every node. No code changes.','Watching checkout-api. Go to bed.'];
export function build(units,add){ B=units.bay; add(PART.drawer,B.z-10,B.z+60); add(PART.lid,B.z,B.z+311); PART.drawer.position.y=B.z*U; cv=document.createElement('canvas'); cv.width=W; cv.height=H; cx=cv.getContext('2d'); tex=new THREE.CanvasTexture(cv); tex.colorSpace=THREE.NoColorSpace; tex.generateMipmaps=true; tex.minFilter=THREE.LinearMipmapLinearFilter; tex.anisotropy=4; uLcd.value=tex;
  $('#cmd').innerHTML=CMD.map((s,i)=>`<p class="vh">${s}</p><button style="top:${(236+i*310-66)/12.04}%" aria-label="Copy line ${i+1}">Copy</button>`).join(''); $$('#cmd button').forEach((b,i)=>b.onclick=()=>{ const ok=()=>{copied=i;ct=1.6;last=''}; navigator.clipboard?.writeText(CMD[i]).then(ok,()=>fallback(CMD[i],ok))||fallback(CMD[i],ok) }) }
function fallback(s,ok){ const t=document.createElement('textarea'); t.value=s; t.style.cssText='position:fixed;opacity:0'; document.body.append(t); t.select(); try{document.execCommand('copy')}catch(e){} t.remove(); ok() }
function draw(){ const n=Math.floor(typed),k=n+'|'+copied; if(k===last)return false; last=k; const c=cx; c.fillStyle='#0b1220'; c.fillRect(0,0,W,H); c.textBaseline='alphabetic'; let left=n; const y0=236,dy=310;
  CMD.forEach((s,i)=>{ const y=y0+i*dy; const t=s.slice(0,Math.max(0,left)); left-=s.length+14; const on=t.length>0; if(!on)return; c.font='560 40px SG'; c.fillStyle='#FF6A3D'; c.fillText(String(i+1),96,y); c.font='480 56px SG'; let x=170; for(const w of t.split(/( )/)){ c.fillStyle=/^(helm|sonde)$/.test(w)&&x===170?'#F3EEE4':/^--/.test(w)?'#8FB4FF':/=|https|\$/.test(w)?'#FFB08F':'#D9DEE8'; c.fillText(w,x,y); x+=c.measureText(w).width } if(t.length===s.length&&left>-14&&left<=0||left>0){ c.font='440 44px SG'; c.fillStyle='#7F8DA6'; c.fillText(SAY[i],170,y+76) } else if(t.length<s.length){ c.fillStyle='#FF6A3D'; c.fillRect(x+6,y-46,26,58) }
    if(t.length===s.length){ c.fillStyle=copied===i?'#FF4B1F':'#1c2740'; c.beginPath(); c.roundRect(W-96-190,y-66,190,92,20); c.fill(); c.font='540 40px SG'; c.fillStyle='#F3EEE4'; c.textAlign='center'; c.fillText(copied===i?'Copied':'Copy',W-96-95,y-6); c.textAlign='left' } });
  tex.needsUpdate=true; return true }
/** how far the drawer is out, 0..1 */
export function update(z,dt,h){
  if(B.z>z+h+80||B.z+330<z-h-80)return false; const to=ss(B.z+430,B.z+150,z); let mv=false; const n=damp(open,to,9,dt); if(Math.abs(n-to)>.0006)mv=true; open=Math.abs(n-to)>.0006?n:to;
  const o=ss(0,.62,open),l=ss(.34,1,open); PART.drawer.position.z=OUT*o*U; const L=PART.lid; L.position.set(0,(B.z+28)*U,(OUT*o-334)*U); L.rotation.x=lerp(Math.PI/2,-.05,l); uLcdOn.value=ss(.55,.95,open);
  const total=CMD.reduce((a,s)=>a+s.length+14,0); if(open>.8&&typed<total){ typed=Math.min(total,typed+dt*62); mv=true } if(ct>0){ ct-=dt; mv=true; if(ct<=0){copied=-1;last=''} } if(draw())mv=true;
  // the buttons lie on the glass of the screen
  const D=view.h/2/((view.w-40)/568)/Math.tan(7*Math.PI/180),S=(view.w-40)/568,f=OUT*o-334,k=D/(D-f),Yc=z+390,el=$('#cmd'); el.style.visibility=open>.9?'visible':'hidden'; const zm=B.z+155.5; el.style.transform=`translateY(${(-(zm-Yc)*(k-1)*S).toFixed(2)}px) scale(${k.toFixed(4)})`;
  return mv }

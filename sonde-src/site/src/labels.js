// names and times that travel with the ends of the units
import * as THREE from 'three'; import { V,view } from './gl.js'; import { SERV,uz } from './parts.js'; import { $ } from './util.js'; import { ms } from './s1.js';
const L=[...SERV,'ledger-db'],v=new THREE.Vector3(); let els=[],on=null; const GAP=14;
export function build(){ $('#lab').innerHTML=L.map((n,i)=>`<p${i>2&&i<7?' class="r"':''}><span>${n}</span><b></b></p>`).join(''); els=[...$('#lab').children].map(e=>({e,b:e.querySelector('b'),t:'',k:''})) }
/** the widths, once per layout */
export function size(){ els.forEach(q=>{q.w=q.e.offsetWidth}) }
/** a name steps back before it meets a line of text or the edge of the window */
const free=(l,r,y,txt,sy)=>{ if(l<GAP||r>view.w-GAP||y<18||y>view.h-18)return false; for(const t of txt)if(r>t[0]-GAP&&l<t[2]+GAP&&y+16>t[1]-sy&&y-16<t[3]-sy+22)return false; return true };
export function update(b,cam,txt,sy){
  const act=b>1.3&&b<2.75; if(act!==on){on=act;$('#lab').style.visibility=act?'visible':'hidden'} if(!act)return; const f=view.h/2/Math.tan(cam.fov*Math.PI/360);
  L.forEach((n,i)=>{ const q=els[i],m=ms[n]||0,z=i<8?uz(9-i)+22.2:uz(0)+44.4; const R=i>2&&i<7; v.copy(V(R?286:-243,R?-8:-m/10-4,z)).applyMatrix4(cam.matrixWorldInverse); const k=f/-v.z,x=view.w/2+v.x*k-(cam.userData.ox||0),y=view.h/2-v.y*k-(cam.userData.oy||0); const tr=R?`translate(${(x+14).toFixed(1)}px,${y.toFixed(1)}px)`:`translate(${(x-view.w-16).toFixed(1)}px,${y.toFixed(1)}px)`; if(tr!==q.k){q.k=tr;q.e.style.transform=tr} const t=m<1?'':Math.round(m).toLocaleString('en-US')+' ms'; if(t!==q.t){q.t=t;q.b.textContent=t} const l=R?x+14:x-16-q.w,o=t&&(R||m>700&&(i<8||m>(ms.payments||0)-500))&&free(l,l+q.w,y,txt,sy)?1:0; if(o!==q.o){q.o=o;q.e.style.transitionDuration=o?'.2s':'.09s';q.e.style.opacity=o} });
}

// the page is the same rack by day: units one under another, the camera travels straight down with a shifted lens
import * as THREE from 'three'; import { U,V,view,R } from './gl.js'; import { PART,copy,uz,UU,CLOCK,BEDZ } from './parts.js'; import { Flip } from './flip.js'; import { $,$$,clamp,lerp,ss,damp,seg } from './util.js'; import { G,castShadow } from './hw.js'; import { material } from './mats.js';
import * as PAPER from './paper.js'; import * as POL from './policy.js'; import * as CON from './console.js'; import * as PRICE from './price.js'; import * as TICK from './ticker.js';
export const page=new THREE.Group(), units={}, TOPZ=uz(CLOCK), SHIFT=390;
//        id        model   U  paint
export const LIST=[['nums','blank2',2,'cream'],['stackh','blank3',3,'night'],['b0','blade',1,'led'],['b1','blade',1,'led'],['b2','blade',1,'led'],['b3','blade',1,'led'],['b4','blade',1,'led'],
 ['slot','slot',1,'cream'],['m0','blank4',4,'cream'],['m1','blank4',4,'cream'],['m2','blank3',3,'cream'],['guardh','blank4',4,'cream'],['panel','panel',6],['insth','blank2',2,'graph'],['bay','bay',7],['under','blank3',3,'graph'],['facts','blank2',2,'graph'],
 ['priceh','blank3',3,'cream'],['spans','spans',2,'cream'],['p0','plan2',2,'cream'],['p1','plan3',3,'orange'],['p2','plan3',3,'night'],['last','blank1',1,'cream']];
export let S=2.59, flip; let scene_; const cull=[];
const tint=(o,c)=>c&&o.traverse(m=>{if(m.isMesh&&/^blade(:|$)/.test(m.material.name))m.material=material('blade:'+c)});
const add=(o,z0,z1)=>{page.add(o);cull.push([o,z0,z1]);return o};
export function build(scene,flipMat){
  scene_=scene; let z=TOPZ; const used={}; for(const [id,part,n,c] of LIST){ z-=n*UU; const o=used[part]||part==='blade'?copy(part):PART[part]; used[part]=1; tint(o,c); o.position.set(0,z*U,0); add(o,z,z+n*UU); units[id]={o,z,n,id} }
  const bottom=z; units.bottom=bottom;
  // the case: the same shell, stretched to the length of the page
  const shell=copy('shell'),D=(uz(0)-bottom)*U; shell.traverse(m=>{ if(!m.isMesh)return; const g=m.geometry.clone(),p=g.attributes.position; for(let i=0;i<p.count;i++)if(p.getY(i)<4.6)p.setY(i,p.getY(i)-D); p.needsUpdate=true; g.computeBoundingSphere(); m.geometry=g }); units.frame=shell; page.add(shell);
  const n=Math.ceil((uz(18)-bottom)/UU); for(let k=0;k<n;k++){ const zz=bottom+k*UU; if(zz>uz(0)-1&&zz>=TOPZ-1)break; const r=k?copy('rail1'):PART.rail1; r.position.set(0,zz*U,.05*U); add(r,zz,zz+UU) }
  TICK.build(units); PAPER.build(units,add); POL.build(units,add); CON.build(units,add); PRICE.build(units,add,cover); CON.cover(cover);
  flip=new Flip(flipMat); flip.mesh.position.y=uz(CLOCK)*U; scene.add(flip.mesh);
  page.userData.page=true; page.visible=false; scene.add(page);
}
let marks=false; const veil={},veiled=new Set();
/** unit numbers hide while something in front of the posts covers them; zA..zB in rack mm, empty to clear */
export function cover(id,a,b){ const k=a===undefined?'':Math.round(a)+','+Math.round(b); if(veil[id]===k)return; veil[id]=k; const want=new Set(); for(const q of Object.values(veil)){ if(!q)continue; const [u,v]=q.split(',').map(Number); for(let i=Math.floor((u-units.bottom)/UU);i<=Math.floor((v-units.bottom)/UU);i++)want.add(i) } const L=$('#um').children; for(const i of veiled)if(!want.has(i)&&L[i])L[i].style.visibility=''; for(const i of want)if(!veiled.has(i)&&L[i])L[i].style.visibility='hidden'; veiled.clear(); want.forEach(i=>veiled.add(i)) }
export function layout(){ if(!marks){ marks=true; const n=Math.round((uz(18)-units.bottom)/UU); let h=''; for(let k=0;k<n;k++)h+=`<i style="--k:${k}">${k+1}</i>`; $('#um').innerHTML=h } S=(view.w-40)/568; const z0=BEDZ+view.h/2/S; document.documentElement.style.setProperty('--u',S+'px'); const flat=view.w<820; $('#page').style.height=flat?'':Math.round((z0-units.bottom+10)*S-view.h)+'px'; if(flat){ for(const e of $$('[data-u]')){e.style.top='';e.style.height='';e.style.transform=''} return }
  $('#um').style.top=((z0-units.bottom)*S-view.h)+'px'; for(const e of $$('[data-u]')){const u=units[e.dataset.u]; e.style.top=((z0-(u.z+u.n*UU))*S-view.h)+'px'; e.style.height=u.n*UU*S+'px'} }
/** z: the level at the middle of the window */
export function update(z,dt){ const h=view.h/2/S+70; let mv=false; for(const [o,a,b] of cull){const v=b>z-h&&a<z+h+40; if(o.visible!==v){o.visible=v;mv=true}} for(const m of [PAPER,POL,CON,PRICE,TICK])if(m.update(z,dt,view.h/2/S))mv=true; return mv }
const dir=new THREE.Vector3(),tg=new THREE.Vector3(),W=[[0,1,.66,.38],[.10,1,.80,.58],[.45,1,.93,.84],[.75,1,.86,.68],[1,1,.55,.25]];
/** the sun crosses the front of the rack once while the page goes by. p: 0 top of the page, 1 bottom */
export function light(z){ const p=clamp((BEDZ-z)/(BEDZ-units.bottom)); const az=lerp(27,-58,p)*Math.PI/180, el=lerp(3,16,p)*Math.PI/180+Math.sin(Math.PI*p)*.52;
  dir.set(Math.sin(az)*Math.cos(el),Math.sin(el),Math.cos(az)*Math.cos(el)).normalize(); let i=0; while(i<W.length-2&&p>W[i+1][0])i++; const t=clamp((p-W[i][0])/(W[i+1][0]-W[i][0]));
  G.uSunC.value.setRGB(lerp(W[i][1],W[i+1][1],t),lerp(W[i][2],W[i+1][2],t),lerp(W[i][3],W[i+1][3],t)).multiplyScalar(lerp(1.9,1.55,clamp(p*8))); G.uCR.value.setRGB(.60,.74,1).multiplyScalar(.62); G.uCD.value.setRGB(.70,.82,1).multiplyScalar(.62); G.uLedA.value.setRGB(.70,.85,1).multiplyScalar(2.5); G.uLedB.value.setRGB(1,.13,.006).multiplyScalar(4); G.uDay.value=1; G.uLedZ.value=units.b4.z; G.uEnvM.value=1; G.uEnvI.value=.62; G.uRise.value=1; G.uGob.value=2; G.uGo.value.set(-120,-1500,200,900);
  tg.set(0,z*U,.4); castShadow(R,scene_,tg,3.75,dir,.9) }

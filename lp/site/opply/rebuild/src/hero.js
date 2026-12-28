import {THREE,R,V,Cam,clamp,lerp,ss,s5,damp,region,screenRT,rectOf,TAU,mobile} from './core.js';
import {jar,jarMats,P,brand} from './jar.js'; import {C} from './print.js';
import * as SH from './shelf.js'; import * as PL from './plane.js'; import ST from './strip.js';
/* The front jar: stands on the shelf, comes to you, turns its back label, lies down on the table */
const S={spin:0,vs:0,user:0,hover:0}; export default S;
const cam=new Cam(), scene=new THREE.Scene(); let J,rt,sun,hemi,caret;
export const LAND=.94, ROLL=1.10; // window heights: touches the table, starts rolling
export function load(){ const M=S.M=jarMats(SH.default.env,1,SH.default.envL,PL.env); J=S.jar=jar(M,0); scene.add(J);
  sun=new THREE.DirectionalLight('#fff6fb',0); sun.position.copy(PL.LIGHT); scene.add(sun); hemi=new THREE.HemisphereLight('#efe8ff','#a99bff',0); hemi.position.set(0,.2,1); scene.add(hemi);
  caret=new THREE.Mesh(new THREE.PlaneGeometry(1,1),new THREE.MeshBasicMaterial({color:C.ink,toneMapped:false})); caret.renderOrder=5; J.spin.add(caret); rt=screenRT(4); cam.position.set(0,0,0); cam.updateMatrixWorld(true); placeCaret(); }
export function placeCaret(){ const c=brand.caret; if(!c||!caret)return; const u=c.cx/4096,v=1-(c.cy-c.size*.31)/916,a=(-.254+u)*TAU*.985,r=.4130; caret.position.set(Math.sin(a)*r,.105+.57*v,Math.cos(a)*r); caret.rotation.y=a; const k=TAU*r*.985/4096; caret.scale.set(Math.max(.010,c.size*.055*k),c.size*.80*.57/916,1); }
const p0=new THREE.Vector3(),p1=new THREE.Vector3(),q0=new THREE.Quaternion(),q1=new THREE.Quaternion(),pts=Array.from({length:8},()=>new THREE.Vector3());
/* light on the jar: from the shelf's own room towards the table's studio, l 0..1 */
export function tone(l){ S.M.u.envK.value=.32*l; S.M.u.uTint.value.setRGB(lerp(1,.93,l),lerp(1,.98,l),lerp(1,.95,l)); }
/* s: scrolled window heights */
export function pose(s){
  const e=s5(clamp(s/.86)), k=ST.k, D=V.h/2/PL.F; S.e=e; p0.copy(SH.default.home).applyMatrix4(SH.cam.matrixWorldInverse); q0.copy(SH.cam.quaternion).invert(); const L0=.085*V.h; p1.set(0,-.4875,(ST.R+1+L0-D)/k);
  J.position.lerpVectors(p0,p1,e); J.position.y+=Math.sin(Math.PI*Math.min(1,e*1.15))*.10*(1-e); J.quaternion.slerpQuaternions(q0,q1,e); const f=SH.cam.f,a=V.w/V.h,g=[-PL.F*a,PL.F*a,PL.F,-PL.F]; const x=clamp((e-.0)/1); cam.frustum(...f.map((v,i)=>lerp(v,g[i],x)),.3,30);
  const turn=Math.PI*ss(clamp((s-.10)/.80)); S.user=lerp(S.user,Math.round(S.user/TAU)*TAU,clamp(s*1.2)*.2); J.spin.rotation.y=turn+S.user; S.turn=J.spin.rotation.y;
  const l=ss(clamp((s-.35)/.5)); tone(l); sun.intensity=2.15*l; hemi.intensity=.34*l; S.lod=6.5*ss(clamp(s/.72)); S.fa=ss(clamp((s-.42)/.42)); S.occ=1-ss(clamp(s/.26)); }
export function rect(){ let i=0; const p=J.position; for(const x of[-.43,.43])for(const y of[-.01,.98])for(const z of[-.43,.43])pts[i++].set(x,y,z).applyQuaternion(J.quaternion).add(p); return rectOf(pts,cam,8); }
export function draw(on=true){ caret.visible=on; region(rt,scene,cam,S.rect=rect(),null,true); }
/* does the cursor touch the jar */
export const hit=(x,y)=>{ const r=S.rect; return !!r&&x>r[0]+10&&x<r[0]+r[2]-10&&y>r[1]+10&&y<r[1]+r[3]-10; };

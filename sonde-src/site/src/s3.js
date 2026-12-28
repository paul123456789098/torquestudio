// the last scene: the rack lifts like a curtain, behind it a wall of the same bedrooms. Lamps go out until only the name is lit
import * as THREE from 'three'; import { U,view,R,uEnc,ENC } from './gl.js'; import { PART,copy,uz,BED,UU } from './parts.js'; import { G,castShadow } from './hw.js'; import { clamp,lerp,ss,rnd,damp } from './util.js'; import * as S1 from './s1.js';
export const PX=520,PZ=5*UU,YW=900; const GW=96,GH=64; let quad,rtA,rtB; const st=new Uint8Array(GW*GH*4),cur=new Float32Array(GW*GH),tex=new THREE.DataTexture(st,GW,GH); tex.minFilter=tex.magFilter=THREE.NearestFilter;
const un={uEnc,tOn:{value:null},tOff:{value:null},tS:{value:tex},uAmb:{value:new THREE.Color()},uLa:{value:1},uZ0:{value:0}}; const J=(()=>{const r=rnd(77);return Float32Array.from({length:GW*GH},()=>r())})();
// four cells wide, twelve floors high
const L={S:['####','####','#...','#...','#...','####','####','...#','...#','...#','####','####'],o:['','','','','####','####','#..#','#..#','#..#','#..#','####','####'],n:['','','','','####','####','#..#','#..#','#..#','#..#','#..#','#..#'],d:['...#','...#','...#','...#','####','####','#..#','#..#','#..#','#..#','####','####'],e:['','','','','####','####','#..#','####','####','#...','####','####']};
export const word=new Set(); { let x=0; for(const ch of 'Sonde'){ L[ch].forEach((r,j)=>[...(r||'')].forEach((c,i)=>{ if(c==='#')word.add((x+i-12)+','+(5-j)) })); x+=5 } }
const id=(c,r)=>((r+GH/2)%GH+GH)%GH*GW+((c+GW/2)%GW+GW)%GW; const own=new Map();
/** one bedroom, seen straight on, lamp lit and lamp out */
function snap(scene){
  const keep=['bedframe','room','props','globe','duvetN','pillowN','sock'].map(n=>PART[n]),vis=[]; const g=new THREE.Group(); scene.add(g); for(let k=0;k<5;k++){const r=copy('rail1'); r.position.set(0,uz(BED+k)*U,.05*U); g.add(r)}
  const walk=o=>o.children.forEach(c=>{vis.push([c,c.visible]);c.visible=false}); walk(S1.rack); scene.children.forEach(c=>{ if(c!==S1.rack&&c!==g){vis.push([c,c.visible]);c.visible=false} }); keep.forEach(o=>o.visible=true);
  const w=1280,h=Math.round(w*PZ/PX),mk=()=>new THREE.WebGLRenderTarget(w,h,{type:THREE.HalfFloatType,samples:4,generateMipmaps:true,minFilter:THREE.LinearMipmapLinearFilter,magFilter:THREE.LinearFilter,anisotropy:4}); const c=new THREE.OrthographicCamera(-PX/2*U,PX/2*U,PZ/2*U,-PZ/2*U,1,40); c.position.set(0,(uz(BED)+PZ/2)*U+3.2,20); c.lookAt(0,(uz(BED)+PZ/2)*U,0);
  G.uDay.value=0; G.uCN.value.setRGB(.36,.52,1).multiplyScalar(.8); G.uCR.value.setRGB(.36,.52,1).multiplyScalar(.20); G.uSunC.value.setRGB(0,0,0); G.uCA.value.setRGB(0,0,0); G.uRise.value=0; G.uEnvM.value=0; G.uEnvI.value=.5; G.uOut.value=0;
  castShadow(R,scene,new THREE.Vector3(0,uz(BED)*U,0),3,new THREE.Vector3(-.4,.4,.8).normalize(),1);
  for(const [k,on] of [[0,1],[1,0]]){ const t=mk(); G.uCW.value.setRGB(1,.58,.25).multiplyScalar(on*1.25); R.setRenderTarget(t); R.clear(); R.render(scene,c); k?rtB=t:rtA=t } R.setRenderTarget(null); un.tOn.value=rtA.texture; un.tOff.value=rtB.texture; vis.forEach(([o,v])=>o.visible=v); scene.remove(g);
}
export function build(scene,bottom){
  snap(scene); un.uZ0.value=bottom;
  const m=new THREE.ShaderMaterial({uniforms:un,vertexShader:'varying vec2 q;void main(){vec4 w=modelMatrix*vec4(position,1.);q=w.xy*100.;gl_Position=projectionMatrix*viewMatrix*w;}',fragmentShader:`precision highp float;varying vec2 q;uniform sampler2D tOn,tOff,tS;uniform vec3 uAmb;uniform float uLa,uZ0;
${ENC}float h(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}
void main(){vec2 g=vec2(q.x/${PX.toFixed(1)}+.5,(q.y-uZ0)/${PZ.toFixed(4)});vec2 c=floor(g),f=g-c;vec2 dx=dFdx(g),dy=dFdy(g);float r=h(c),r2=h(c+7.7);if(r>.5)f.x=1.-f.x;vec2 s=(c+vec2(${GW/2},${GH/2})+.5)/vec2(${GW}.,${GH}.);float on=texture2D(tS,s).r;
vec3 a=textureGrad(tOff,f,dx,dy).rgb,b=max(textureGrad(tOn,f,dx,dy).rgb-a,0.);vec3 t=mix(vec3(1.,.92,.80),vec3(1.,1.22,1.7),r2*r2*.8);gl_FragColor=vec4(enc(a*uAmb*(.75+.5*r)+b*t*on*uLa*(.75+.5*r2)),1.);}`}); m.toneMapped=false;
  quad=new THREE.Mesh(new THREE.PlaneGeometry(900,900),m); quad.position.set(0,bottom*U,-YW*U); quad.layers.set(0); scene.add(quad); quad.visible=false; for(let i=0;i<cur.length;i++)cur[i]=J[i]<.42?1:0;
}

export const show=v=>{ if(quad.visible===v)return false; quad.visible=v; return true };
/** which cell of the wall is under a point of the window */
export function pick(px,py,cam){ const v=new THREE.Vector3((px+(cam.userData.ox||0))/view.w*2-1,1-(py+(cam.userData.oy||0))/view.h*2,.5); cam.clearViewOffset(); v.unproject(cam).sub(cam.position); const t=(-YW*U-cam.position.z)/v.z,x=(cam.position.x+v.x*t)*100,y=(cam.position.y+v.y*t)*100; return [Math.floor(x/PX+.5),Math.floor((y-un.uZ0.value)/PZ)] }
export const toggle=(c,r)=>{ const k=c+','+r; own.set(k,!(cur[id(c,r)]>.5)); live=true };
let live=true,lastF=-1,at=null,zone=[],zk=''; export const D1c=33;
/** boxes of text in window px: the lamps behind them go out and come back when the text has passed */
export function quiet(list){ if(!at)return; const {X,Y,D,f,oy}=at,cx=p=>Math.floor((X+(p-view.w/2)*D/f)/PX+.5),cy=p=>Math.floor((Y-(p+oy-view.h/2)*D/f-un.uZ0.value)/PZ); const n=list.map(([a,b,c,d])=>[cx(a),cy(d),cx(c),cy(b)]),k=n.join(); if(k!==zk){zk=k;zone=n;live=true} }
const behind=(c,r)=>{ for(const z of zone)if(c>=z[0]&&c<=z[2]&&r>=z[1]&&r<=z[3])return true; return false };
/** q: windows of scroll since the bottom of the rack; f: how far the lamps have gone out */
export function lamps(f,dt){ if(!live&&f===lastF)return false; lastF=f; let mv=false; for(let r=0;r<GH;r++)for(let c=0;c<GW;c++){ const i=r*GW+c,cc=c-GW/2,rr=r-GH/2,key=cc+','+rr; const W=word.has(cc+','+(rr-WR)); const base=J[i]<.42; let to; const t0=.15+J[(i*7)%J.length]*.7; if(own.has(key))to=own.get(key)?1:0; else if(zone.length&&behind(cc,rr))to=0; else to=f>t0?(W?1:0):(base?1:0); if(cur[i]!==to){ const d=dt*7; cur[i]=to>cur[i]?Math.min(to,cur[i]+d):Math.max(to,cur[i]-d); mv=true } st[i*4]=cur[i]*255; st[i*4+3]=255 } tex.needsUpdate=true; live=mv; return true }
export let WR=-14; // floor on which the middle of the name sits
export function place(cam,q,z0,S){ // z0: level of the window centre when the rack starts to lift
  const f=view.h/2/Math.tan(7*Math.PI/180), t=ss(.70,2.1,q), sh=lerp(390,0,t), oy=sh*S; const D0=f/S+YW, D1=D1c*PX*f/view.w; const D=Math.exp(lerp(Math.log(D0),Math.log(D1),t)), w=(D-D0)/(D1-D0); const lv=z0-Math.min(q,1.25)*view.h/S; const L0=lv+390-390*S*D0/f, zW=un.uZ0.value+(WR+.5)*PZ, L1=zW+PZ*view.h/(view.w/D1c)*PX/PZ*.13; const L=lerp(L0,L1,w), X=lerp(0,-PX/2,w);
  const Yc=L+oy*D/f; at={X,Y:Yc,D,f,oy}; cam.fov=14; cam.position.set(X*U,Yc*U,(D-YW)*U); cam.quaternion.identity(); cam.near=Math.max(.5,(D-YW)*U*.12); cam.far=D*U+30; cam.userData.ox=0; cam.userData.oy=oy; cam.updateProjectionMatrix(); cam.updateMatrixWorld(); return {t,lv} }
/** the curtain leaves faster than the page */
export const lift=q=>q>0?q*q*.62:0;
export function tone(q){ const d=ss(0,1.1,q); un.uAmb.value.setRGB(lerp(1.5,.55,d),lerp(1.25,.62,d),lerp(1.15,.85,d)); un.uLa.value=lerp(1.0,1.25,d) }

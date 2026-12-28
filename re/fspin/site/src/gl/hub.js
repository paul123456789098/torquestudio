import * as THREE from 'three'; import {material,RUBV,RUBF,METF,BAKV,U} from './mat.js'; import {lathe} from './tyre.js'; import {metal,part} from './pit.js';
const V3=(...a)=>new THREE.Vector3(...a),V4=(...a)=>new THREE.Vector4(...a),RED=[1,.03,.016],WH=[.86,.93,1];
function lamp(c,t,w,h,W,col){const C=V3(...c),d=V3(...t).sub(C).normalize(),z=d.negate(),x=V3(0,0,1).cross(z).normalize(),y=z.clone().cross(x),L=W/(Math.PI*w*h);return{c:C,x:x.multiplyScalar(w/2),y:y.multiplyScalar(h/2),L:V3(...col).multiplyScalar(L)}}
// wheel face looks along +x; the camera stands there too
export const FACERIG=()=>[lamp([1.15,-1.25,1.15],[0,0,0],1.5,.34,62,WH),lamp([1.3,1.15,.35],[0,0,0],.26,1.7,34,WH),lamp([.35,.1,1.5],[0,0,0],1.8,.24,30,WH),lamp([2.4,-.2,-.9],[0,0,0],1.4,.6,9,WH),lamp([.5,1.5,-.9],[0,0,0],1.2,.22,16,RED),lamp([-.6,-1.3,-.7],[0,0,.1],1.4,.2,30,RED)];
// a brake that has worked: colour runs from dull red to orange with heat
export const HEAT=METF.replace('uniform float uEx,uDim;','uniform float uEx,uDim,uHeat,uPick; uniform vec3 uRing;').replace('put(c*uDim);}',`float rr=length(vO.yz),w=ss(uRing.x-.012,uRing.x+.010,rr)*(1.-ss(uRing.y-.006,uRing.y+.004,rr)),ang=atan(vO.y,vO.z),nn=texture(tNoise,vec2(ang*1.6,rr*9.)).r,T=uHeat*w*mix(.70,1.10,nn)*(.80+.34*ss(.112,.140,rr))+uHeat*w*(1.-ao)*.75; T=clamp(T,0.,1.45);
  vec3 em=vec3(1.,.035+.27*T*T*T,.006+.07*T*T*T*T)*pow(T,2.7)*5.; c=c*(1.-.55*min(T,1.))+em; c+=vec3(1.,.045,.03)*uPick*uRing.z*(.55+.6*(1.-ao)); put(c*uDim);}`);
// the same roller shutter as in the pit, seen square on; the hot brake lights it too
const WALV=/* glsl */`in vec3 position; uniform mat4 modelMatrix,viewMatrix,projectionMatrix; out vec3 vP; void main(){vec4 w=modelMatrix*vec4(position,1.);vP=w.xyz;gl_Position=projectionMatrix*viewMatrix*w;}`;
const WALF=/* glsl */`in vec3 vP; uniform sampler2D tMap; uniform vec4 uR0,uR1,uGl; uniform vec3 uMx; uniform float uZ;
void main(){float z=vP.z-uZ; vec2 u=vec2(vP.y/16.+.5+.03,1.-z/4.18); if(z<0.){put(vec3(0.));return;} vec3 a=texture(tMap,uR0.xy+u*uR0.zw).rgb,b=texture(tMap,uR1.xy+u*uR1.zw).rgb; float A=lum(a*a)*uMx.x; float fall=mix(1.,.03,ss(-.12,.60,vP.z)); vec3 c=(b*b*uMx.y*uGl.x+a*a*uMx.x*uGl.z*exp(-vP.y*vP.y*.16))*fall;
  float ph=fract(z/.095); vec3 n=normalize(vec3(1.,0.,cos(ph*PI)*.75)),d=-vP+vec3(.12,0,0); float r2=dot(d,d); c+=vec3(1.,.085,.014)*uGl.y*(.06+.06*texture(tNoise,vP.yz*.7).r)*pow(max(dot(n,d/sqrt(r2)),0.),3.)/(pow(r2,1.7)+.08); put(c*ss(0.02,.42,z));}`;
export function hub(A){
  const{G,J,T}=A,fg=new THREE.Scene(),bg=new THREE.Scene(),lit={value:[0,0,0,0,0]},wheel=new THREE.Group(),core=new THREE.Group(),P={};fg.add(wheel,core);
  const tu={tRub:{value:T.rub},tSide:{value:T.side},tE0:{value:null},tE1:{value:null},tTiles:{value:T.tiles},uLit:lit,uEm:{value:V4()},uEm2:{value:V3(1,1,1)},uTurn:{value:0},uBlur:{value:0},uIdx:{value:0},uPrint:{value:0},uAmb:{value:.95},uDim:{value:1},uFree:{value:0},uTile:{value:new Int32Array([-1,-1,-1,-1,-1,-1])},uLoc:{value:new THREE.Matrix3()}};
  const ty=new THREE.Mesh(lathe(J.ov,384),material(RUBV,RUBF,tu,{NOLAMP:1})),li=new THREE.Mesh(lathe(J.iv,192,true),material(RUBV,RUBF,{...tu,uAmb:{value:.2}},{NOLAMP:1,PLAIN:1}));for(const o of[ty,li]){o.frustumCulled=false;wheel.add(o)}
  for(const[k,m]of[['rim','al'],['nut','red']]){P[k]=part(G,k,metal(m,{},{uLit:lit}));wheel.add(P[k])}
  const heat={uHeat:{value:0},uPick:{value:0}},pick={};
  for(const[k,m,ring]of[['disc','cb',[.100,.166,1]],['bell','ti',[.2,.2,1]],['bobbins','st',[.2,.2,1]],['axle','st',null],['caliper','red',null]]){const mt=metal(m,{},{uLit:lit});if(ring){mt.fragmentShader=mt.fragmentShader.replace(METF,HEAT);pick[k]={value:0};Object.assign(mt.uniforms,{uHeat:heat.uHeat,uPick:pick[k],uRing:{value:V3(...ring)}})}P[k]=part(G,k,mt);core.add(P[k])}
  const back=new THREE.Mesh(new THREE.CylinderGeometry(.232,.232,.30,96,1,true).rotateZ(Math.PI/2).translate(-.10,0,0),A.dark),cap=new THREE.Mesh(new THREE.CircleGeometry(.232,64).rotateY(Math.PI/2).translate(-.12,0,0),A.dark);for(const o of[back,cap]){o.frustumCulled=false;wheel.add(o)}
  const wu={tMap:{value:T.b},uR0:{value:V4(...A.L.b.r[0])},uR1:{value:V4(...A.L.b.r[1])},uMx:{value:V3(...A.L.b.m.slice(0,3))},uGl:{value:V4(1,0,.25,0)},uZ:{value:-.62}},wall=new THREE.Mesh(new THREE.PlaneGeometry(10,6).rotateY(Math.PI/2).rotateX(Math.PI/2),material(WALV,WALF,wu,{},{side:THREE.DoubleSide}));wall.position.set(-.95,0,1.2);wall.frustumCulled=false;bg.add(wall);
  return{fg,bg,wheel,core,P,tu,heat,pick,cap,back,wu}}

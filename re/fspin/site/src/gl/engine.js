import * as THREE from 'three'; import {Pass,rt,tex,relief,gather,envTex,tileArray,lutTex} from './prep.js'; import {U,material} from './mat.js'; import {geometry,bitmap,bytes,inflate} from './assets.js'; import {RIG,LAMP} from './pit.js'; import {LTC1,LTC2} from './ltc.js';
const V3=(...a)=>new THREE.Vector3(...a);
export function boot(canvas){
  const R=new THREE.WebGLRenderer({canvas,antialias:false,depth:false,stencil:false,alpha:false,powerPreference:'high-performance'});R.autoClear=false;R.toneMapping=THREE.NoToneMapping;R.outputColorSpace=THREE.LinearSRGBColorSpace;R.info.autoReset=false;R.debug.checkShaderErrors=!!window.__DEV;
  const lt=(d)=>{const t=new THREE.DataTexture(d,64,64,THREE.RGBAFormat,THREE.HalfFloatType);t.minFilter=t.magFilter=THREE.LinearFilter;t.needsUpdate=true;return t};
  const c=Math.cos(LAMP.tilt),s=Math.sin(LAMP.tilt),lamp=[0,1,2,3,4].map(j=>new THREE.Vector4((j-2)*LAMP.x,LAMP.y-.012*c,LAMP.z-.012*s,5/(Math.PI*Math.PI/4*.225*.225)*1.1));
  Object.assign(U,{uCam:{value:V3()},uExp:{value:Math.pow(2,.25)},uK:{value:RIG()},uLamp:{value:lamp},uLampN:{value:new THREE.Vector2(c,s)},uLampC:{value:V3(1,.022,.010)},tL1:{value:lt(LTC1())},tL2:{value:lt(LTC2())},tEnvW:{value:null},tEnvR:{value:null},tEnvL:{value:null},tNoise:{value:null},uG:{value:V3(1,1,1)}});
  return R}
// 'We are' and the wordmark, as they are painted on the ground: 2.47 x .95 m
function paint(word){const W=3600,H=880,c=document.createElement('canvas');c.width=W;c.height=H;const g=c.getContext('2d',{willReadFrequently:false}),X=W/2.47,Y=H/.95;g.fillStyle='#000';g.fillRect(0,0,W,H);g.fillStyle='#fff';
  g.save();g.translate(.45*X,H);const s=1.997*X/552;g.scale(s,.3929*Y/36);g.translate(0,-36);for(const d of word)g.fill(new Path2D(d));g.restore();
  g.save();g.translate(.36*X,H-.535*Y);g.transform(1,0,-.20,3.3*Y/X,0,0);g.font='640 '+Math.round(.163*X)+'px Hub';g.fontStretch='expanded';g.letterSpacing='-2px';g.fillText('We are',0,0);g.restore();
  const t=new THREE.CanvasTexture(c);t.flipY=false;t.format=THREE.RedFormat;t.wrapS=t.wrapT=THREE.ClampToEdgeWrapping;t.minFilter=THREE.LinearMipmapLinearFilter;t.anisotropy=16;t.colorSpace=THREE.NoColorSpace;return t}
export async function load(R,need={}){
  const J=JSON.parse(new TextDecoder().decode(await bytes('tyre.json'))),L=JSON.parse(new TextDecoder().decode(await bytes('light.json')));
  const[G,e,b,rh,rd,ah,ac,ms,mc,nz,sh,sp,env,lut]=await Promise.all([geometry(),bitmap('lt_e.webp'),bitmap('lt_b.webp'),bitmap('rub_h.webp'),bitmap('rub_d.webp'),bitmap('asph_h.webp'),bitmap('asph_c.webp'),bitmap('met_s.webp'),bitmap('met_c.webp'),bitmap('noise.webp'),bitmap('side_h.webp'),bitmap('side_p.webp'),inflate('env.bin'),inflate('lut.bin')]);
  const T={},at=tex(e,{wrap:false,mip:false,aniso:1}),r=L.e.r;
  T.e0=gather(R,at,[r[0],r[1],r[2],r[3]],768,512);T.e1=gather(R,at,[r[4],r[5],r[6]],384,256);T.f0=gather(R,at,[r[7],r[8],r[9],r[10]],1280,976);T.f1=gather(R,at,[r[11],r[12],r[13]],320,244);at.dispose();
  T.b=tex(b,{wrap:false,mip:false});T.rub=relief(R,rh,rd,1024,1024,256,256,1);T.side=relief(R,sh,sp,4096,512,942,118,1.6,0,false);T.as=relief(R,ah,null,1536,1536,500,500,3.2,1);T.asc=tex(ac);T.word=paint(need.word);
  {const a=tex(ms),q=tex(mc),t=rt(1024,1024,{mip:true,wrap:true,aniso:8});new Pass('uniform sampler2D a,b;void main(){o=vec4(textureLod(a,vU,0.).r,textureLod(b,vU,0.).r,0.,1.);}',{a:{value:a},b:{value:q}}).run(R,t);a.dispose();q.dispose();T.met=t.texture}
  U.tNoise.value=tex(nz);U.tMet={value:T.met};
  {const u=new Uint32Array(env.buffer),mips=[];let o=0;for(let g=0;g<3;g++){const m=[];for(let k=0;k<6;k++){const n=(512>>k)*(256>>k);m.push(u.subarray(o,o+n));o+=n}mips.push(m)}['tEnvW','tEnvR','tEnvL'].forEach((k,g)=>U[k].value=envTex(R,mips[g],512,256))}
  U.tLut={value:lutTex(R,new Uint32Array(lut.buffer),40)};
  T.tiles=tileArray(R,640,768,30);
  return{G,J,L,T,dark:material('in vec3 position;uniform mat4 modelMatrix,viewMatrix,projectionMatrix;void main(){gl_Position=projectionMatrix*viewMatrix*modelMatrix*vec4(position,1.);}','void main(){o=vec4(.012,.011,.012,1.);}',{},{},{side:THREE.DoubleSide})}}
/* a camera described the way the Blender one is; the reference frame 1512x827 covers any window */
export function aim(cam,v,W,H,jit=[0,0],ax=.5,ay=.5){
  const D=Math.PI/180,t=v.tgt,x=t[0]+v.dist*Math.sin(v.yaw*D),y=t[1]-v.dist*Math.cos(v.yaw*D);cam.position.set(x,y,v.h);cam.up.set(0,0,1);cam.lookAt(t[0],t[1],t[2]);cam.updateMatrixWorld(true);cam.matrixWorldInverse.copy(cam.matrixWorld).invert();
  const k=36/v.lens,rw=1512,rh=827,s=Math.min(W/rw,H/rh)*(v.zoom||1),vw=W/s,vh=H/s,x0=(rw-vw)*ax,y0=(rh-vh)*ay,sx=(v.shift?.[0]||0),sy=(v.shift?.[1]||0),n=.05,f=40;     // visible part of the frame
  const l=((x0+jit[0]/s)/rw-.5+sx)*k*n,r=((x0+vw+jit[0]/s)/rw-.5+sx)*k*n,tp=((.5-(y0+jit[1]/s)/rh)*rh/rw+sy)*k*n,b=((.5-(y0+vh+jit[1]/s)/rh)*rh/rw+sy)*k*n;
  cam.projectionMatrix.makePerspective(l,r,tp,b,n,f);cam.projectionMatrixInverse.copy(cam.projectionMatrix).invert();return cam}
export {rt,Pass};

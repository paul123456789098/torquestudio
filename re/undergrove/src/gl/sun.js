import {THREE,R} from './core.js';
/* one low sun with real penumbrae: a depth map from the light, blockers searched first, then a disc of taps as wide as the distance asks for */
export class Sun{
  constructor(size=2048){ this.size=size; const t=this.dt=new THREE.DepthTexture(size,size,THREE.UnsignedIntType); t.format=THREE.DepthFormat; t.minFilter=t.magFilter=THREE.NearestFilter; this.rt=new THREE.WebGLRenderTarget(size,size,{depthTexture:t,depthBuffer:true,format:THREE.RedFormat,type:THREE.UnsignedByteType,minFilter:THREE.NearestFilter,magFilter:THREE.NearestFilter});
    this.cam=new THREE.OrthographicCamera(-1,1,1,-1,1,1400); this.scene=new THREE.Scene(); this.list=[]; this.dir=new THREE.Vector3(-.62,.42,.66).normalize(); this.basic=new THREE.MeshBasicMaterial({side:THREE.DoubleSide}); this.half=1;
    this.u={sMap:{value:t},sMat:{value:new THREE.Matrix4()},sDir:{value:this.dir},sK:{value:new THREE.Vector4(1/size,.052,1400,1)},sCol:{value:new THREE.Vector3(3.6,3.1,2.45)},sQ:{value:1},sFade:{value:0}}; this.d0=this.dir.clone(); }
  /* frame: middle and half sizes in mm */
  aim(c,hw,hh){ const q=this.cam; q.left=-hw;q.right=hw;q.top=hh;q.bottom=-hh; q.near=1;q.far=1400; q.position.copy(this.dir).multiplyScalar(700).add(c); q.up.set(0,1,0); q.lookAt(c); q.updateMatrixWorld(true); q.updateProjectionMatrix(); this.u.sMat.value.set(.5,0,0,.5,0,.5,0,.5,0,0,.5,.5,0,0,0,1).multiply(q.projectionMatrix).multiply(q.matrixWorldInverse); this.u.sK.value.w=hh/hw; this.u.sK.value.y=.052/(2*hw)*1400; }
  /* items: [mesh, depthMaterial|null] drawn with their own world matrices */
  draw(items){ const o=[]; for(const[m,mat]of items){ if(!m.visible)continue; let v=true; for(let p=m.parent;p;p=p.parent) if(!p.visible) v=false; if(!v)continue; o.push([m,m.material,m.parent]); m.material=mat||this.basic; } const s=this.scene; s.children=[]; for(const[m]of o) s.children.push(m); s.matrixWorldAutoUpdate=false; for(const[m]of o) m.updateWorldMatrix(true,false); R.setRenderTarget(this.rt); R.setClearColor(0xffffff,1); R.clear(true,true,false); R.render(s,this.cam); for(const[m,mt]of o) m.material=mt; s.children=[]; R.setClearColor(0,0); }
}
export const SUNFS=`
uniform sampler2D sMap; uniform mat4 sMat; uniform vec3 sDir,sCol; uniform vec4 sK; uniform float sSeed,sQ,sFade;
float ign(vec2 p){ return fract(52.9829189*fract(dot(p,vec2(.06711056,.00583715)))); }
float sunVis(vec3 W,vec3 N,float bias,int taps){ if(sFade>.995) return 1.;
  vec4 q=sMat*vec4(W+N*bias,1.); vec3 p=q.xyz; if(p.x<=0.||p.x>=1.||p.y<=0.||p.y>=1.) return 1.; float a0=6.2832*fract(ign(gl_FragCoord.xy)+sSeed); vec2 ar=vec2(1.,1./sK.w); float zb=0.,nb=0.; float sr=.020; int nq=sQ>.5?10:6; taps=sQ>.5?taps:taps/2;
  for(int i=0;i<nq;i++){ float r=sqrt((float(i)+.5)/float(nq))*sr,a=a0+float(i)*2.39996; float d=texture2D(sMap,p.xy+vec2(cos(a),sin(a))*r*ar).r; if(d<p.z-.0004){ zb+=d; nb+=1.; } }
  if(nb<.5) return 1.; float pen=clamp((p.z-zb/nb)*sK.y,sK.x*1.2,.03); float s=0.; for(int i=0;i<taps;i++){ float r=sqrt((float(i)+.5)/float(taps))*pen,a=a0+float(i)*2.39996+1.; s+=step(p.z-.0004,texture2D(sMap,p.xy+vec2(cos(a),sin(a))*r*ar).r); } return mix(s/float(taps),1.,sFade); }`;

import {THREE,rnd,clamp} from './core.js';
import {LIQ} from './liquid.js';
/* bare lacquered wall above the water: brushed, dark, lit by what comes back off the surface */
export function innerMaterial(env,U){
  const m=new THREE.ShaderMaterial({uniforms:U,side:THREE.DoubleSide,vertexShader:'varying vec3 W; void main(){ vec4 w=modelMatrix*vec4(position,1.); W=w.xyz; gl_Position=projectionMatrix*viewMatrix*w; }',
   fragmentShader:`#include <common>
   uniform samplerCube envMap; vec3 ENV(vec3 d,float r){return textureLod(envMap,d,ENVMAP_MAX_LOD*r*(2.-r)).rgb;} varying vec3 W; ${LIQ}
   void main(){ vec3 V=normalize(W-cameraPosition); float r=length(W.xz); vec3 n=r>20.?normalize(vec3(-W.x,0.,-W.z)):vec3(0.,1.,0.); float s=atan(W.x,-W.z)*RR; float br=sin(s*7.3+sin(W.y*.05)*2.)*.5+sin(s*17.1+1.3)*.3+sin(s*41.7+W.y*.02)*.25+sin(s*97.)*.12; n=normalize(n+vec3(br*.022*n.z,0.,-br*.022*n.x));
     vec3 q=reflect(V,n); float up=W.y-yL; float gap=exp(-max(0.,up)/9.); float cs=min(3.5,caus(vec2(s*.030,W.y*.030),time*1.1))*exp(-max(0.,up)/3.2)*smoothstep(0.,1.2,up); float side=.4+.6*smoothstep(-26.,20.,s); float roof=smoothstep(14.,1.,yL+12.-W.y);
     vec3 e=ENV(q,.34)*.20+ENV(n,1.)*.07; vec3 al=vec3(.74,.75,.70); vec3 l=lampP-W; float d=length(l); l/=d; vec3 h=normalize(l-V), t=normalize(vec3(-n.z,0.,n.x)); float ht=dot(h,t),hb=h.y; float sp=exp(-(ht*ht/.105+hb*hb/.030)/max(.05,dot(h,n)*dot(h,n)));
     vec3 c=al*(e*side*(.35+.65*lit)*mix(1.,.45,roof*step(0.,up))+key*lit*(.030*cs+.006*gap)+lamp*(max(0.,dot(n,l))*.16+sp*.8)/(1.+d*d*.005)); gl_FragColor=vec4(c,1.); }`}); m.envMap=env; return m;
}
/* loose soil that comes away when you scroll, and one drop that keeps falling from the tip of the root */
export class Crumbs{
  constructor(env,geoms){ const N=this.N=110, r=rnd(31); const g=new THREE.IcosahedronGeometry(1,3), p=g.attributes.position; const h=(x,y,z)=>Math.sin(x*3.1+1.3*Math.sin(y*2.7))*.5+Math.sin(y*4.3+z*2.1)*.3+Math.sin(z*7.7+x*5.1)*.2+.35*Math.sin(x*13.+y*11.)*Math.sin(z*12.); for(let i=0;i<p.count;i++){ const x=p.getX(i),y=p.getY(i),z=p.getZ(i),k=1+.22*h(x,y,z); p.setXYZ(i,x*k,y*k*.84,z*k*.92); } g.computeVertexNormals();
    this.m=new THREE.InstancedMesh(g,new THREE.MeshStandardMaterial({color:0xffffff,roughness:.92,envMap:env,envMapIntensity:1.1}),N); this.m.instanceMatrix.setUsage(THREE.DynamicDrawUsage); this.m.frustumCulled=false; this.m.castShadow=false; this.m.receiveShadow=true; const c=new THREE.Color(); for(let i=0;i<N;i++){ const t=r(); c.setRGB(.055+.10*t,.030+.055*t,.016+.028*t); this.m.setColorAt(i,c); }
    this.a=Array.from({length:N},()=>({on:0,x:0,y:0,z:0,v:0,vx:0,s:1,ax:r()*6,ay:r()*6,w:(r()-.5)*7,w2:(r()-.5)*7})); this.o=new THREE.Object3D(); this.debt=0; this.r=r; this.live=0; }
  update(dt,vel,y,half,on,floor){ let n=0; const r=this.r, sp=Math.abs(vel); this.debt=on?Math.min(9,this.debt+Math.min(60,sp*.018)*dt):0; const top=y+half+3; this.a.forEach((q,i)=>{ if(!q.on&&this.debt>1){ this.debt--; q.on=1; const u=r(); q.x=(r()-.5)*50; q.z=u<.3?6+r()*16:-2+r()*6; q.y=y+half*(r()*2-1+.6); q.v=2+r()*8; q.vx=(r()-.5)*3; q.s=.12+Math.pow(r(),3)*.95; }
      if(q.on){ q.v+=150*dt; q.y-=q.v*dt; q.x+=q.vx*dt; q.ax+=q.w*dt; q.ay+=q.w2*dt; if(q.y<y-half-6||q.y<floor) q.on=0; n++; } const o=this.o; o.position.set(q.x,q.on?q.y:-9999,q.z); o.rotation.set(q.ax,q.ay,0); o.scale.setScalar(q.on?q.s:0); o.updateMatrix(); this.m.setMatrixAt(i,o.matrix); }); this.m.visible=n>0; if(n||this.live) this.m.instanceMatrix.needsUpdate=true; this.live=n; return n>0; }
}

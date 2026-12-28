import {THREE,R,rnd} from './core.js';
/* light through a moving surface: a sheet of water bends a grid of rays, each patch of the grid carries the light that fell on it.
   three slightly different bends for red, green and blue give the thin coloured edges. repeats in both directions */
const K=[[1,2],[2,-1],[3,1],[-2,3],[4,-1],[1,-4],[3,4],[-5,2],[5,3],[2,6],[-6,-1],[4,-5],[7,2],[-3,7],[6,6],[-8,3]];
export class Caustics{
  constructor(n=1024,g=200){
    this.n=n; this.t=new THREE.WebGLRenderTarget(n,n,{type:THREE.HalfFloatType,format:THREE.RGBAFormat,depthBuffer:false,samples:4,wrapS:THREE.RepeatWrapping,wrapT:THREE.RepeatWrapping,generateMipmaps:true,minFilter:THREE.LinearMipmapLinearFilter,magFilter:THREE.LinearFilter}); this.t.texture.anisotropy=4;
    const grad=K.map(k=>{ const l=Math.hypot(...k); return [k,l]; }); const rr=rnd(9);
    const gs=grad.map(([k,l])=>{ const a=.0060/Math.pow(l,1.75)*6.2831853, ph=(rr()*6.283).toFixed(3), om=(Math.sqrt(l)*(.55+.25*rr())*(rr()<.5?-1:1)).toFixed(3); return `g+=vec2(${k[0]}.,${k[1]}.)*${a.toFixed(6)}*cos(6.2831853*(${k[0]}.*p.x+${k[1]}.*p.y)+${ph}+t*${om});`; }).join('\n');
    const P=new Float32Array((g+1)*(g+1)*2), I=new Uint32Array(g*g*6); let k=0; for(let j=0;j<=g;j++)for(let i=0;i<=g;i++){ P[k++]=i/g*1.26-.13; P[k++]=j/g*1.26-.13; } k=0; for(let j=0;j<g;j++)for(let i=0;i<g;i++){ const a=j*(g+1)+i,b=a+1,c=a+g+1,d=c+1; if((i+j)&1){ I[k++]=a;I[k++]=b;I[k++]=c;I[k++]=b;I[k++]=d;I[k++]=c; } else { I[k++]=a;I[k++]=b;I[k++]=d;I[k++]=a;I[k++]=d;I[k++]=c; } }
    const G=new THREE.InstancedBufferGeometry(); G.setAttribute('position',new THREE.BufferAttribute(P,2)); G.setIndex(new THREE.BufferAttribute(I,1)); G.instanceCount=3;
    this.u={t:{value:0},d:{value:1}}; this.m=new THREE.RawShaderMaterial({glslVersion:THREE.GLSL3,uniforms:this.u,depthTest:false,depthWrite:false,side:THREE.DoubleSide,transparent:true,blending:THREE.CustomBlending,blendSrc:THREE.OneFactor,blendDst:THREE.OneFactor,blendEquation:THREE.AddEquation,
      vertexShader:`precision highp float; in vec2 position; uniform float t,d; out vec2 o; flat out vec3 m; void main(){ vec2 p=position,g=vec2(0.); ${gs} float k=float(gl_InstanceID); vec2 q=p-g*d*(1.+.024*(k-1.)); o=p; m=vec3(k<.5?1.:0.,abs(k-1.)<.5?1.:0.,k>1.5?1.:0.); gl_Position=vec4(q*2.-1.,0.,1.); }`,
      fragmentShader:`precision highp float; in vec2 o; flat in vec3 m; out vec4 c; void main(){ vec2 a=dFdx(o),b=dFdy(o); float i=min(24.,abs(a.x*b.y-a.y*b.x)*${(n*n).toFixed(1)}); c=vec4(m*i,1.); }`});
    G.boundingSphere=new THREE.Sphere(new THREE.Vector3(),9); const q=new THREE.Mesh(G,this.m); q.frustumCulled=false; this.s=new THREE.Scene(); this.s.add(q); this.cam=new THREE.OrthographicCamera(-1,1,1,-1,0,1); }
  run(t){ if(t===this.last) return; this.last=t; this.u.t.value=t; const p=R.getRenderTarget(); R.setRenderTarget(this.t); R.setClearColor(0,1); R.clear(true,false,false); R.render(this.s,this.cam); R.setRenderTarget(p); R.setClearColor(0,0); }
  get tex(){ return this.t.texture; }
}

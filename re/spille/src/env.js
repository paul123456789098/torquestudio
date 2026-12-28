import * as THREE from 'three';
const load=u=>new Promise((r,j)=>{const i=new Image();i.onload=()=>r(i);i.onerror=j;i.src=u});
export {load};
export async function envTex(url){ // atlas 2048x3072: level 0 on top, levels 1..6 in the row below
  const im=await load(url), S=im.width; const mk=(x,y,s)=>{const c=document.createElement('canvas');c.width=c.height=s;c.getContext('2d',{willReadFrequently:false}).drawImage(im,x,y,s,s,0,0,s,s);return c};
  const lv=[mk(0,0,S)]; let x=0; for(let k=1;k<7;k++){const s=S>>k;lv.push(mk(x,S,s));x+=s}
  for(let s=S>>7;s>=1;s>>=1){const c=document.createElement('canvas');c.width=c.height=s;c.getContext('2d').drawImage(lv[6],0,0,s,s);lv.push(c)}
  const t=new THREE.Texture(lv[0]); t.mipmaps=lv; t.generateMipmaps=false; t.minFilter=THREE.LinearMipmapLinearFilter; t.magFilter=THREE.LinearFilter; t.flipY=false; t.colorSpace=THREE.NoColorSpace; t.needsUpdate=true; return t;
}
export async function tex(url,o={}){const im=await load(url);const t=new THREE.Texture(im);t.flipY=!!o.flip;t.colorSpace=o.srgb?THREE.SRGBColorSpace:THREE.NoColorSpace;t.wrapS=t.wrapT=o.clamp?THREE.ClampToEdgeWrapping:THREE.RepeatWrapping;t.anisotropy=o.aniso||8;t.generateMipmaps=o.mip!==false;t.minFilter=o.mip===false?THREE.LinearFilter:THREE.LinearMipmapLinearFilter;t.premultiplyAlpha=false;t.needsUpdate=true;return t}

// 8-bit cube-root atlas -> half float levels, with the 8-bit steps smoothed out
export function envFloat(r,src,range){
  const S=src.image.width, n=src.mipmaps.length; const rt=new THREE.WebGLRenderTarget(S,S,{type:THREE.HalfFloatType,format:THREE.RGBAFormat,depthBuffer:false,generateMipmaps:false,minFilter:THREE.LinearMipmapLinearFilter,magFilter:THREE.LinearFilter});
  rt.texture.mipmaps=[...Array(n)].map((_,i)=>({width:Math.max(1,S>>i),height:Math.max(1,S>>i)})); 
  const m=new THREE.ShaderMaterial({glslVersion:THREE.GLSL3,depthTest:false,depthWrite:false,uniforms:{t:{value:src},l:{value:0},k:{value:range}},vertexShader:`out vec2 u;void main(){u=position.xy*.5+.5;gl_Position=vec4(position.xy,0.,1.);}`,
    fragmentShader:`precision highp float;in vec2 u;out vec4 o;uniform sampler2D t;uniform int l;uniform float k;void main(){ivec2 s=textureSize(t,l),p=ivec2(u*vec2(s));vec3 c=texelFetch(t,p,l).rgb,a=vec3(0.);float w=0.;int R=l<3?3:1;for(int y=-R;y<=R;y++)for(int x=-R;x<=R;x++){vec3 q=texelFetch(t,clamp(p+ivec2(x,y),ivec2(0),s-1),l).rgb;vec3 d=abs(q-c);float g=step(max(d.r,max(d.g,d.b)),2.2/255.)*exp(-float(x*x+y*y)*.16);a+=q*g;w+=g;}a/=w;o=vec4(a*a*a*k,1.);}`});
  const sc=new THREE.Scene(),q=new THREE.Mesh(new THREE.PlaneGeometry(2,2),m);q.frustumCulled=false;sc.add(q);const cam=new THREE.Camera();
  for(let i=0;i<n;i++){m.uniforms.l.value=i;r.setRenderTarget(rt,0,i);r.render(sc,cam)} r.setRenderTarget(null); src.dispose(); m.dispose(); return rt.texture}

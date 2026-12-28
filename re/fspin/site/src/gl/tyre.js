import * as THREE from 'three';
// lathe from the measured profile: x along the axle, angle from the top towards +y
export function lathe(P,seg=384,flip=false){
  const K=P.length,s=[0]; for(let i=1;i<K;i++)s[i]=s[i-1]+Math.hypot(P[i][0]-P[i-1][0],P[i][1]-P[i-1][1]);
  const pn=P.map((p,i)=>{const a=P[Math.max(0,i-1)],b=P[Math.min(K-1,i+1)];let nx=-(b[1]-a[1]),nr=b[0]-a[0];const l=Math.hypot(nx,nr)||1;nx/=l;nr/=l;return flip?[-nx,-nr]:[nx,nr]});
  const n=(seg+1)*K,pos=new Float32Array(n*3),nor=new Float32Array(n*3),aux=new Float32Array(n*2),idx=new Uint32Array(seg*(K-1)*6);let o=0;
  for(let j=0;j<=seg;j++){const t=j/seg-.5,a=t*2*Math.PI,S=Math.sin(a),C=Math.cos(a);for(let i=0;i<K;i++){const q=j*K+i;pos[q*3]=P[i][0];pos[q*3+1]=P[i][1]*S;pos[q*3+2]=P[i][1]*C;nor[q*3]=pn[i][0];nor[q*3+1]=pn[i][1]*S;nor[q*3+2]=pn[i][1]*C;aux[q*2]=t;aux[q*2+1]=s[i]/s[K-1];}}
  for(let j=0;j<seg;j++)for(let i=0;i<K-1;i++){const a=j*K+i,b=a+K;if(flip){idx.set([a,b+1,a+1,a,b,b+1],o)}else idx.set([a,a+1,b+1,a,b+1,b],o);o+=6}
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(pos,3));g.setAttribute('normal',new THREE.BufferAttribute(nor,3));g.setAttribute('aux',new THREE.BufferAttribute(aux,2));g.setIndex(new THREE.BufferAttribute(idx,1));g.boundingSphere=new THREE.Sphere(new THREE.Vector3(),1e9);return g}

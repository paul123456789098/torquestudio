// Three-strand cord with a burning end
import * as THREE from 'three';
export function ropeGeometry(pts,R=.03,o={}){
  const curve=pts.isCurve?pts:new THREE.CatmullRomCurve3(pts.map(p=>new THREE.Vector3(...p)),false,'centripetal');const L=curve.getLength(),N=o.seg||Math.ceil(L/R*2.6),K=o.sides||9,pitch=o.pitch||R*5.6;curve.arcLengthDivisions=Math.max(400,N*2);curve.updateArcLengths();
  const P=[],Nn=[],A=[],S=[],M=[],I=[];const T=new THREE.Vector3(),n=new THREE.Vector3(),b=new THREE.Vector3(),c=new THREE.Vector3(),pn=new THREE.Vector3(0,0,1);
  // parallel transport frame
  const fr=[];let t0=curve.getTangentAt(0);n.crossVectors(Math.abs(t0.z)<.9?new THREE.Vector3(0,0,1):new THREE.Vector3(0,1,0),t0).normalize();
  for(let i=0;i<=N;i++){const u=i/N;curve.getPointAt(u,c);curve.getTangentAt(u,T);n.addScaledVector(T,-n.dot(T)).normalize();b.crossVectors(T,n);fr.push([c.clone(),T.clone(),n.clone(),b.clone(),u*L]);}
  for(let s=0;s<3;s++){const base=P.length/3;for(let i=0;i<=N;i++){const [cc,TT,nn,bb,l]=fr[i];const a=l/pitch*Math.PI*2+s*2.0944,ca=Math.cos(a),sa=Math.sin(a);
      const ex=new THREE.Vector3().addScaledVector(nn,ca).addScaledVector(bb,sa),et=new THREE.Vector3().addScaledVector(nn,-sa).addScaledVector(bb,ca);const slope=2*Math.PI*R*.5/pitch;
      const dir=TT.clone().addScaledVector(et,slope).normalize(),e2=new THREE.Vector3().crossVectors(dir,ex).normalize();const sc=cc.clone().addScaledVector(ex,R*.50);
      for(let k=0;k<=K;k++){const f=Math.PI+k/K*Math.PI*2,x=Math.cos(f),y=Math.sin(f);const nx=ex.x*x+e2.x*y,ny=ex.y*x+e2.y*y,nz=ex.z*x+e2.z*y;P.push(sc.x+nx*R*.53,sc.y+ny*R*.53,sc.z+nz*R*.53);Nn.push(nx,ny,nz);const ao=THREE.MathUtils.smoothstep(x,-.9,.75);A.push(.12+.88*ao);S.push(l);M.push(9+k/K*.49);}
      if(i<N)for(let k=0;k<K;k++){const p=base+i*(K+1)+k,q=p+1;I.push(p,q,q+K+1,p,q+K+1,p+K+1);}}}
  const g=new THREE.BufferGeometry();const at=(k,a,z)=>g.setAttribute(k,new THREE.BufferAttribute(new Float32Array(a),z));at('position',P,3);at('normal',Nn,3);at('aAO',A,1);at('aS',S,1);at('aM',M,1);g.setIndex(I);g.computeBoundingSphere();g.userData={curve,L};return g;
}

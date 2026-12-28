// forty patch cables: position based ropes. Units: mm, x right, y back, z up. No drawing here.
export const NC=40,NN=20,LEN=300,PLUG=41,RAD=1.9;
export const PORTS=Array.from({length:NC},(_,i)=>[82-19*13.6/2+13.6*(i%20),65.4+(i<20?60.5:27.5)]);
export const HOLE=[96,-168,46,30];                            // floor grommet: centre x, y, half axes
const SEG=(LEN-PLUG)/(NN-2);
export class Ropes{
  constructor(rest){
    this.p=new Float32Array(NC*NN*3); this.q=new Float32Array(NC*NN*3); this.w=new Float32Array(NC*NN).fill(1); this.on=new Uint8Array(NC).fill(1); this.back=new Float32Array(NC).fill(-1); this.from=new Float32Array(NC*3); this.slide=0; this.awake=1; this.grab=null;
    let s=7; const R=()=>{s=(s*16807)%2147483647;return s/2147483647};
    for(let c=0;c<NC;c++){ const [px,pz]=PORTS[c],a=R()*6.283,r=Math.sqrt(R())*.86; const hx=HOLE[0]+Math.cos(a)*r*HOLE[2]*.55+(px-82)*.22,hy=HOLE[1]+Math.sin(a)*r*HOLE[3]; for(let n=0;n<NN;n++){ const i=(c*NN+n)*3,t=Math.max(0,(n-1)/(NN-2)),e=t*t; this.p[i]=n?px+(hx-px)*e:px; this.p[i+1]=n===0?0:-PLUG-Math.sin(Math.PI*t)*70*(1+R()*.1)+(hy+PLUG)*e; this.p[i+2]=n===0?pz:pz+(0-pz)*e-24*Math.sin(Math.PI*t)*0 } this.w[c*NN+NN-1]=0; this.w[c*NN]=this.w[c*NN+1]=0 }
    if(rest)for(let i=0;i<this.p.length;i++)this.p[i]=rest[i]/50; this.q.set(this.p);
    this.home=Float32Array.from(this.p);
  }
  unplug(c,kick=1){ if(!this.on[c])return; this.on[c]=0; this.back[c]=-1; const i=c*NN; this.w[i]=this.w[i+1]=1; for(const n of [0,1]){ const k=(i+n)*3; this.q[k]=this.p[k]-(Math.sin(c*7.1)*.9)*kick; this.q[k+1]=this.p[k+1]+(2.4+Math.abs(Math.sin(c*3.3))*2.6)*kick; this.q[k+2]=this.p[k+2]-(.6+Math.abs(Math.cos(c*5.7))*1.6)*kick } this.awake=1 }
  replug(c){ if(this.on[c]||this.back[c]>=0)return; this.back[c]=0; const i=c*NN*3; for(let k=0;k<6;k++)this.f=this.f||new Float32Array(NC*6),this.f[c*6+k]=this.p[i+k]; this.w[c*NN]=this.w[c*NN+1]=0; this.awake=1 }
  step(dt,slide){
    const {p,q,w}=this; if(Math.abs(slide-this.slide)>.01)this.awake=1; this.slide=slide; if(!this.awake)return false;
    const sub=Math.max(1,Math.min(6,Math.round(dt/.0055))),h=dt/sub; let mv=0;
    for(let s=0;s<sub;s++){
      for(let c=0;c<NC;c++){ const i=c*NN; if(this.on[c]){ const [x,z]=PORTS[c]; p[i*3]=x;p[i*3+1]=-slide;p[i*3+2]=z;p[i*3+3]=x;p[i*3+4]=-PLUG-slide;p[i*3+5]=z; q.set(p.subarray(i*3,i*3+6),i*3) }
        else if(this.back[c]>=0){ const t=this.back[c]=Math.min(1,this.back[c]+h/.62),e=t<.72?(t/.72)*(t/.72)*(3-2*t/.72):1,[x,z]=PORTS[c],f=this.f,o=c*6,g=30*(1-Math.max(0,(t-.72)/.28)**2),lift=Math.sin(Math.PI*Math.min(1,t/.72))*26; const T=[x,-slide-g,z,x,-slide-g-PLUG,z]; for(let k=0;k<6;k++)p[i*3+k]=f[o+k]+(T[k]-f[o+k])*e+(k%3===2?lift:k%3===1?-lift*.6:0); q.set(p.subarray(i*3,i*3+6),i*3); if(t>=1){this.on[c]=1;this.back[c]=-1} } }
      const G=9800*h*h,dr=Math.pow(.988,h/.0055);
      for(let i=0;i<w.length;i++){ if(!w[i])continue; const k=i*3; for(let a=0;a<3;a++){ const v=(p[k+a]-q[k+a])*dr; q[k+a]=p[k+a]; p[k+a]+=Math.max(-14,Math.min(14,v)) } p[k+2]-=G }
      if(this.grab){ const k=this.grab.i*3; for(let a=0;a<3;a++){p[k+a]+=(this.grab.to[a]-p[k+a])*.55} }
      for(let it=0;it<9;it++){
        for(let c=0;c<NC;c++)for(let n=0;n<NN-1;n++)this.link(c*NN+n,c*NN+n+1,n?SEG:PLUG,1);
        for(let c=0;c<NC;c++){ this.link(c*NN,c*NN+2,PLUG+SEG*.985,.5); for(let n=1;n<NN-2;n++)this.link(c*NN+n,c*NN+n+2,SEG*1.985,.17) }
        if(it%4===2)this.collide(); this.bounds(h);
      }
    }
    for(let i=0;i<p.length;i++)mv=Math.max(mv,Math.abs(p[i]-q[i])); this.still=mv<.075*sub?(this.still||0)+1:0; if(this.still>14&&!this.grab&&![...this.back].some(b=>b>=0)){this.awake=0;q.set(p)} return true;
  }
  link(a,b,l,k){ const {p,w}=this,W=w[a]+w[b]; if(!W)return; const i=a*3,j=b*3; let x=p[j]-p[i],y=p[j+1]-p[i+1],z=p[j+2]-p[i+2]; const d=Math.sqrt(x*x+y*y+z*z)||1e-6; if(k<1&&d>l)return; const s=(d-l)/d/W*k; x*=s;y*=s;z*=s; p[i]+=x*w[a];p[i+1]+=y*w[a];p[i+2]+=z*w[a];p[j]-=x*w[b];p[j+1]-=y*w[b];p[j+2]-=z*w[b] }
  bounds(){ const {p,q,w}=this; for(let i=0;i<w.length;i++){ if(!w[i])continue; const k=i*3,n=i%NN,r=n<2?4.6:RAD; if(p[k+2]<r){ p[k+2]=r; const f=.55; q[k]+=(p[k]-q[k])*f; q[k+1]+=(p[k+1]-q[k+1])*f }
      if(p[k+1]>-15&&Math.abs(p[k])<284&&p[k+2]>36&&n>1)p[k+1]=-15; if(p[k+1]>-15&&Math.abs(p[k])<284&&p[k+2]>36&&n<2&&!this.on[i/NN|0]&&this.back[i/NN|0]<0)p[k+1]=-15 } }
  collide(){ // thin cables do not pass through each other: segment against segment, hashed
    const {p,w}=this,C=18,M=new Map(),D=RAD*2.02; const n=NC*NN;
    for(let i=0;i<n;i++){ if(i%NN===NN-1)continue; const k=i*3,x=(p[k]+p[k+3])/2/C|0,y=(p[k+1]+p[k+4])/2/C|0,z=(p[k+2]+p[k+5])/2/C|0,h=(x+64)+(y+128)*256+(z+8)*65536; (M.get(h)||M.set(h,[]).get(h)).push(i) }
    for(const [h,L] of M)for(const o of [0,1,256,65536,257,65537,65792,65793,255,65535,-255+65536,65536-256+1]){ const Q=M.get(h+o); if(!Q)continue; for(const a of L)for(const b of Q){ if(o===0&&b<=a)continue; const ca=a/NN|0,cb=b/NN|0; if(ca===cb)continue; this.seg(a,b,(a%NN===0||b%NN===0)?D+3.2:D) } } }
  seg(a,b,D){ const {p,w}=this,i=a*3,j=b*3; const ux=p[i+3]-p[i],uy=p[i+4]-p[i+1],uz=p[i+5]-p[i+2],vx=p[j+3]-p[j],vy=p[j+4]-p[j+1],vz=p[j+5]-p[j+2],rx=p[i]-p[j],ry=p[i+1]-p[j+1],rz=p[i+2]-p[j+2]; const A=ux*ux+uy*uy+uz*uz,B=ux*vx+uy*vy+uz*vz,E=vx*vx+vy*vy+vz*vz,c=ux*rx+uy*ry+uz*rz,f=vx*rx+vy*ry+vz*rz,den=A*E-B*B; let s=den>1e-6?Math.min(1,Math.max(0,(B*f-c*E)/den)):0,t=(B*s+f)/E; if(t<0){t=0;s=Math.min(1,Math.max(0,-c/A))}else if(t>1){t=1;s=Math.min(1,Math.max(0,(B-c)/A))}
    let x=rx+ux*s-vx*t,y=ry+uy*s-vy*t,z=rz+uz*s-vz*t; const d2=x*x+y*y+z*z; if(d2>=D*D||d2<1e-8)return; const d=Math.sqrt(d2),wa=w[a]*(1-s)+w[a+1]*s,wb=w[b]*(1-t)+w[b+1]*t,W=wa+wb; if(W<1e-4)return; const g=(D-d)/d/W*.42; x*=g;y*=g;z*=g; const S=[[i,(1-s)*w[a]],[i+3,s*w[a+1]],[j,-(1-t)*w[b]],[j+3,-t*w[b+1]]]; for(const [k,m] of S){p[k]+=x*m;p[k+1]+=y*m;p[k+2]+=z*m} }
}

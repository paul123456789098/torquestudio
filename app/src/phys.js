// steel balls between a plate and a glass: 2D contacts, page coordinates (y down), design px.
export const R0=10;
export class World{
 constructor(sec,cap=1400){this.sec=sec;this.cap=cap;this.n=0;const F=()=>new Float32Array(cap);this.x=F();this.y=F();this.vx=F();this.vy=F();this.px=F();this.py=F();this.ux=F();this.uy=F();this.z=F().fill(R0);this.sl=F();this.k=new Uint8Array(cap);this.tag=new Int16Array(cap);this.cn=new Float32Array(cap*2);this.ct=new Uint8Array(cap);this.sq=new Uint8Array(cap);this.jm=new Uint8Array(cap);
  this.big=[];this.g=1500;this.gx=0;this.damp=.18;this.e=.42;this.eb=.28;this.fr=.12;this.mag=null;this.fields=[];this.cell=21;this.cons=[];this.acc=0;this.time=0;this.rate=1;this.solidMin=6;this.floor=null;this.ceil=null;this.fin=null;this.wallL=-1e9;this.wallR=1e9;this.onHit=null;this.awakeAbove=-1e9;this.vib=0;}
 add(x,y,vx=0,vy=0,tag=0){if(this.n>=this.cap)return -1;const i=this.n++;this.x[i]=x;this.y[i]=y;this.vx[i]=vx;this.vy[i]=vy;this.z[i]=R0;this.sl[i]=0;this.k[i]=0;this.tag[i]=tag;this.cn[i*2]=this.cn[i*2+1]=0;this.ct[i]=0;this.sq[i]=0;this.jm[i]=0;return i;}
 del(i){const j=--this.n;if(i!==j){for(const a of [this.x,this.y,this.vx,this.vy,this.px,this.py,this.ux,this.uy,this.z,this.sl,this.k,this.tag,this.ct,this.sq,this.jm])a[i]=a[j];this.cn[i*2]=this.cn[j*2];this.cn[i*2+1]=this.cn[j*2+1];}}
 wake(){this.sl.fill(0,0,this.n);}
 burst(X,Y,r,f){for(let i=0;i<this.n;i++){const dx=this.x[i]-X,dy=this.y[i]-Y,d=Math.hypot(dx,dy);if(d>r)continue;const q=f*(1-d/r)/(d+4);this.vx[i]+=dx*q;this.vy[i]+=dy*q-f*.22*(1-d/r);this.sl[i]=0;this.jm[i]=0;}for(const b of this.big){if(b.fixed||b.noGrab||b.hide)continue;const dx=b.x-X,dy=b.y-Y,d=Math.hypot(dx,dy);if(d>r+b.r)continue;const q=f*.55*(1-d/(r+b.r))/(d+4);b.vx+=dx*q;b.vy+=dy*q-f*.3*(1-d/(r+b.r));}}
 quiet(v){const q=v*v;for(let i=0;i<this.n;i++)if(this.sl[i]<=.45&&this.vx[i]*this.vx[i]+this.vy[i]*this.vy[i]>q)return false;for(const b of this.big)if(b.drag||b.held||!b.fixed&&!b.noGrab&&b.vx*b.vx+b.vy*b.vy>q)return false;return true;}
 // combined distance to standing shapes: relief + pins; returns [d,nx,ny] in this._s
 samp(x,y){const s=this.sec,W=s.W;let u=(x-s.lx0)*s.dsn-.5,v=y*s.dsn-.5;if(u<0||v<0||u>=W-1||v>=s.H-1){this._d=99;return 99;}const i=u|0,j=v|0;u-=i;v-=j;const o=j*W+i,C=s.C;const a=C[o],b=C[o+1],c=C[o+W],d=C[o+W+1];this._gx=((b-a)*(1-v)+(d-c)*v)*s.dsn;this._gy=((c-a)*(1-u)+(d-b)*u)*s.dsn;this._o=o;return this._d=(a*(1-u)+b*u)*(1-v)+(c*(1-u)+d*u)*v;}
 hAt(){const s=this.sec;if(s.P&&s.P[this._o]<s.S[this._o])return s.pinH;return s.hNow[s.L[this._o]]||0;}
 // left alone for long: what trembles on one spot falls asleep
 settle(){const {x,y,sl}=this,A=this.an||(this.an=new Float32Array(this.cap*2).fill(1e9));for(let i=0;i<this.n;i++){const dx=x[i]-A[i*2],dy=y[i]-A[i*2+1];if(dx*dx+dy*dy<49)sl[i]=1;else{A[i*2]=x[i];A[i*2+1]=y[i];}}}
 step(dtReal){if(this.hush){this.ht=(this.ht||0)+dtReal;if(this.ht>.6){this.ht=0;this.settle();}}const H=1/240;this.acc+=Math.min(dtReal,.05)*this.rate;let c=0;while(this.acc>=H&&c<12){this.sub(H);this.acc-=H;c++;}if(c>=12)this.acc=0;return c;}
 sub(dt){this.time+=dt;const {x,y,vx,vy,px,py,ux,uy,sl}=this;const n=this.n,g=this.g,gx=this.gx,dm=1-this.damp*dt;const M=this.mag;
  for(let i=0;i<n;i++){px[i]=x[i];py[i]=y[i];if(this.ct[i]<9){if(++this.ct[i]>3)this.cn[i*2]=this.cn[i*2+1]=0;}else if(!this.sq[i])this.jm[i]=0;if(M){const dx=M.x-x[i],dy=M.y-y[i],d2=dx*dx+dy*dy;if(d2<M.r*M.r){const d=Math.sqrt(d2)+1;const f=M.f*(1-d/M.r);vx[i]+=dx/d*f*dt;vy[i]+=dy/d*f*dt;const q=1-3.2*dt;vx[i]*=q;vy[i]*=q;sl[i]=0;this.jm[i]=0;}}
   if(sl[i]>.45){vx[i]=vy[i]=0;ux[i]=uy[i]=0;continue;}
   for(const F of this.fields)F(i,dt,this);
   vx[i]=(vx[i]+gx*dt)*dm;vy[i]=(vy[i]+g*dt)*dm;const sp=vx[i]*vx[i]+vy[i]*vy[i];if(sp>2.6e6){const q=Math.sqrt(2.6e6/sp);vx[i]*=q;vy[i]*=q;}ux[i]=vx[i];uy[i]=vy[i];x[i]+=vx[i]*dt;y[i]+=vy[i]*dt;}
  for(const b of this.big){b.px=b.x;b.py=b.y;if(b.fixed)continue;if(b.drag){const k=1-Math.exp(-dt*26);b.vx=(b.drag.x-b.x)*k/dt;b.vy=(b.drag.y-b.y)*k/dt;const s=Math.hypot(b.vx,b.vy);if(s>2600){b.vx*=2600/s;b.vy*=2600/s;}}else{b.vx=(b.vx+gx*dt)*dm;b.vy=(b.vy+(b.g??g)*dt)*dm;}b.ux=b.vx;b.uy=b.vy;b.x+=b.vx*dt;b.y+=b.vy*dt;}
  // grid
  const cs=this.cell;let x0=1e9,x1=-1e9,y0=1e9,y1=-1e9;for(let i=0;i<n;i++){if(x[i]<x0)x0=x[i];if(x[i]>x1)x1=x[i];if(y[i]<y0)y0=y[i];if(y[i]>y1)y1=y[i];}
  if(!n){x0=y0=0;x1=y1=1;}const nx=Math.min(400,((x1-x0)/cs|0)+3),ny=Math.min(400,((y1-y0)/cs|0)+3);const NC=nx*ny;if(!this.hd||this.hd.length<NC){this.hd=new Int32Array(NC*1.3|0);}const hd=this.hd;hd.fill(-1,0,NC);if(!this.nx_)this.nx_=new Int32Array(this.cap),this.ce=new Int32Array(this.cap);const nxt=this.nx_,ce=this.ce;
  for(let i=0;i<n;i++){const cx=Math.min(nx-2,((x[i]-x0)/cs|0)+1),cy=Math.min(ny-2,((y[i]-y0)/cs|0)+1);const c=cy*nx+cx;ce[i]=c;nxt[i]=hd[c];hd[c]=i;}
  const D=2*R0,D2=D*D;const nb=[0,1,nx-1,nx,nx+1];if(!this.pa)this.pa=new Int32Array(this.cap*8),this.pn=new Float32Array(this.cap*8);let np=0;const pa=this.pa,pn=this.pn;
  for(let it=0;it<3;it++){const first=it===0;
   if(!this.solo)for(let i=0;i<n;i++){const c=ce[i];for(let q=0;q<5;q++){let j=hd[c+nb[q]];if(q===0)j=nxt[i];for(;j>=0;j=nxt[j]){const dx=x[j]-x[i],dy=y[j]-y[i];const d2=dx*dx+dy*dy;if(d2>=D2||d2<1e-6)continue;const si=sl[i]>.45,sj=sl[j]>.45;if(si&&sj)continue;if(this.lay&&Math.abs(this.z[i]-this.z[j])>15)continue;const d=Math.sqrt(d2);const nxx=dx/d,nyy=dy/d;const pen=D-d;
      if(first&&np<pa.length/2-1){const rv=(ux[j]-ux[i])*nxx+(uy[j]-uy[i])*nyy;pa[np*2]=i;pa[np*2+1]=j;pn[np]=rv;np++;if(rv<-46){if(si)sl[i]=0;if(sj)sl[j]=0;}}
      let wi=.5,wj=.5;if(sl[i]>.45){wi=0;wj=1;}else if(sl[j]>.45){wi=1;wj=0;}const m=pen*.92;x[i]-=nxx*m*wi;y[i]-=nyy*m*wi;x[j]+=nxx*m*wj;y[j]+=nyy*m*wj;}}}
   for(const b of this.big){const dm2=2*Math.sqrt(R0*b.r);const dq=dm2*dm2;for(let i=0;i<n;i++){const dx=x[i]-b.x,dy=y[i]-b.y;const d2=dx*dx+dy*dy;if(d2>=dq||d2<1e-6)continue;if(this.lay&&this.z[i]>40)continue;const d=Math.sqrt(d2),nxx=dx/d,nyy=dy/d,pen=dm2-d;if(first){const rv=(ux[i]-b.ux)*nxx+(uy[i]-b.uy)*nyy;if(rv<0){const jj=-(1+.35)*rv;ux[i]+=nxx*jj;uy[i]+=nyy*jj;}if(rv<-20||b.drag)sl[i]=0;}
     const wb=(b.fixed||b.drag)?0:.035;x[i]+=nxx*pen*(1-wb);y[i]+=nyy*pen*(1-wb);b.x-=nxx*pen*wb;b.y-=nyy*pen*wb;}}
   for(let a=0;a<this.big.length;a++)for(let c=a+1;c<this.big.length;c++){const p=this.big[a],q=this.big[c];const dm3=2*Math.sqrt(p.r*q.r);const dx=q.x-p.x,dy=q.y-p.y,d=Math.hypot(dx,dy);if(d>=dm3||d<1e-4)continue;const pen=dm3-d,nxx=dx/d,nyy=dy/d;const wp=(p.fixed||p.drag)?0:1/(p.r*p.r),wq=(q.fixed||q.drag)?0:1/(q.r*q.r),w=wp+wq||1;p.x-=nxx*pen*wp/w;p.y-=nyy*pen*wp/w;q.x+=nxx*pen*wq/w;q.y+=nyy*pen*wq/w;if(first){const rv=(q.ux-p.ux)*nxx+(q.uy-p.uy)*nyy;if(rv<0){p._bx=(p._bx||0)+nxx*rv*.55*wp/w*2;p._by=(p._by||0)+nyy*rv*.55*wp/w*2;q._bx=(q._bx||0)-nxx*rv*.55*wq/w*2;q._by=(q._by||0)-nyy*rv*.55*wq/w*2;}}}
   if(this.fin){const F=this.fin,rr=F.r+R0;for(let i=0;i<n;i++){const dx=x[i]-F.x,dy=y[i]-F.y,d2=dx*dx+dy*dy;if(d2>=rr*rr||d2<1e-6)continue;const d=Math.sqrt(d2),m=Math.min((rr-d)*.5,7);x[i]+=dx/d*m;y[i]+=dy/d*m;sl[i]=0;this.jm[i]=0;}}
   for(let i=0;i<n;i++){if(sl[i]>.45)continue;this.wall(i,first);}
   for(const b of this.big)if(!b.fixed)this.wallBig(b,first);
   for(const c of this.cons)c(this,dt,it);}
  const inv=1/dt;for(let i=0;i<n;i++){if(sl[i]>.45){x[i]=px[i];y[i]=py[i];continue;}vx[i]=(x[i]-px[i])*inv;vy[i]=(y[i]-py[i])*inv;}
  // bounce
  for(let q=0;q<np;q++){const i=pa[q*2],j=pa[q*2+1],rv=pn[q];if(rv>-34)continue;const dx=x[j]-x[i],dy=y[j]-y[i],d=Math.sqrt(dx*dx+dy*dy)||1;const nxx=dx/d,nyy=dy/d;const cv=(vx[j]-vx[i])*nxx+(vy[j]-vy[i])*nyy;const want=-this.eb*rv;const dv=(want-cv)*.5;if(dv>0){if(sl[i]<=.45){vx[i]-=nxx*dv;vy[i]-=nyy*dv;}if(sl[j]<=.45){vx[j]+=nxx*dv;vy[j]+=nyy*dv;}}}
  const wn=this.wn;for(let i=0;i<n;i++){if(sl[i]>.45)continue;if(wn&&wn[i*3+2]!==0){const nxx=wn[i*3],nyy=wn[i*3+1],rv=wn[i*3+2];const cv=vx[i]*nxx+vy[i]*nyy;if(rv<-34){const want=-this.e*rv;if(want>cv){vx[i]+=nxx*(want-cv);vy[i]+=nyy*(want-cv);}}const tx=-nyy,ty=nxx;const vt=vx[i]*tx+vy[i]*ty;const f=vt*Math.min(1,this.fr*8*dt);vx[i]-=tx*f;vy[i]-=ty*f;wn[i*3+2]=0;}
   const s2=vx[i]*vx[i]+vy[i]*vy[i];if(this.jm[i]>4)sl[i]=1;else if(y[i]<this.awakeAbove&&!this.hush){sl[i]=0;if(this.vib&&s2<900&&Math.random()<dt*7){vx[i]+=(Math.random()-.5)*this.vib;vy[i]-=Math.random()*this.vib*.6;}}else if(s2<130)sl[i]+=dt;else if(s2>700)sl[i]=0;else sl[i]=Math.max(0,sl[i]-dt*.5);}
  for(const b of this.big){if(b.fixed){b.vx=b.vy=0;continue;}b.vx=(b.x-b.px)*inv+(b._bx||0);b.vy=(b.y-b.py)*inv+(b._by||0);b._bx=b._by=0;if(b.wn){const rv=b.wn[2],cv=b.vx*b.wn[0]+b.vy*b.wn[1];if(rv<-60&&!b.drag){const want=-(b.e||.55)*rv;if(want>cv){b.vx+=b.wn[0]*(want-cv);b.vy+=b.wn[1]*(want-cv);}if(this.onHit)this.onHit(b,rv);}b.wn=null;}
   // roll on the plate
   const s=Math.hypot(b.vx,b.vy);if(!b.noRoll){if(s>3)rotQ(b.q,-b.vy/s*-1,b.vx/s,0,s*dt/b.r);}}
 }
 wall(i,first){const {x,y}=this;if(x[i]<this.wallL+R0)x[i]=this.wallL+R0;else if(x[i]>this.wallR-R0)x[i]=this.wallR-R0;if(this.ceil!==null&&y[i]<this.ceil+R0)y[i]=this.ceil+R0;if(this.floor){const f=this.floor(x[i],i);if(y[i]>f-R0){if(first&&this.uy[i]>0)this.hit(i,0,-1,-this.uy[i]);y[i]=f-R0;}}
  // inside the lanes: straight rails, nothing to get caught on
  if(this.laneP&&y[i]>this.laneY&&y[i]<this.laneB){const c=Math.round(x[i]/this.laneP)*this.laneP;if(x[i]<c-.8)x[i]=c-.8;else if(x[i]>c+.8)x[i]=c+.8;return;}
  if(this.sq[i]){if(first)this.sq[i]--;return;}
  const d=this.samp(x[i],y[i]);if(d<R0){const h=this.hAt();if(h<this.solidMin||this.lay&&this.z[i]-R0>h-2)return;const re=h>=R0?R0:Math.sqrt(Math.max(1,R0*R0-(R0-h)*(R0-h)));if(d>=re)return;let gx=this._gx,gy=this._gy;const l=Math.sqrt(gx*gx+gy*gy);if(l<.05){y[i]-=1;return;}gx/=l;gy/=l;const pen=Math.min(re-d,6);const cn=this.cn,ox=cn[i*2],oy=cn[i*2+1];
   // caught between two shapes: leave along the bisector instead of rattling from one to the other
   if((ox||oy)&&ox*gx+oy*gy<.5){let bx=ox+gx,by=oy+gy;const bl=Math.sqrt(bx*bx+by*by);if(bl<.25){this.sq[i]=26;this.jm[i]++;return;}bx/=bl;by/=bl;const m=Math.min(pen/Math.max(.35,gx*bx+gy*by),2.4);x[i]+=bx*m;y[i]+=by*m;}else{x[i]+=gx*pen;y[i]+=gy*pen;}
   cn[i*2]=gx;cn[i*2+1]=gy;this.ct[i]=0;if(first){const rv=this.ux[i]*gx+this.uy[i]*gy;if(rv<0)this.hit(i,gx,gy,rv);}}}
 hit(i,nx,ny,rv){const w=this.wn||(this.wn=new Float32Array(this.cap*3));if(rv<w[i*3+2]){w[i*3]=nx;w[i*3+1]=ny;w[i*3+2]=rv;}}
 wallBig(b,first){const lim=b.r,wl=this.bigL??this.wallL,wr=this.bigR??this.wallR;if(b.x<wl+lim){b.x=wl+lim;if(first&&b.ux<0)b.wn=[1,0,b.ux];}else if(b.x>wr-lim){b.x=wr-lim;if(first&&b.ux>0)b.wn=[-1,0,-b.ux];}
  if(this.floor){const f=(b.floor?b.floor(b.x):this.floor(b.x,-1));if(b.y>f-lim){if(first&&b.uy>0)b.wn=[0,-1,-b.uy];b.y=f-lim;}}
  // probe the shapes around the circle
  const K=20;for(let q=0;q<K;q++){const a=q/K*6.2832;const cx=b.x+Math.cos(a)*b.r*.72,cy=b.y+Math.sin(a)*b.r*.72;const d=this.samp(cx,cy);if(d>b.r*.5)continue;const h=this.hAt();if(h<(this.solidBig??this.solidMin))continue;const re=h>=b.r?b.r:Math.sqrt(Math.max(1,b.r*b.r-(b.r-h)*(b.r-h)));let gx=this._gx,gy=this._gy;const l=Math.hypot(gx,gy);if(l<.05)continue;gx/=l;gy/=l;const sx=cx-gx*d,sy=cy-gy*d;const dx=b.x-sx,dy=b.y-sy,dd=Math.hypot(dx,dy);if(dd<re&&dd>1e-3){const nx=dx/dd,ny=dy/dd;const pen=Math.min(re-dd,10);b.x+=nx*pen;b.y+=ny*pen;if(first){const rv=b.ux*nx+b.uy*ny;if(rv<0&&(!b.wn||rv<b.wn[2]))b.wn=[nx,ny,rv];}}}}
}
// rotate quaternion q (x,y,z,w) about world axis by angle; screen y is down, world y is up
export function rotQ(q,ax,ay,az,an){const s=Math.sin(an/2),c=Math.cos(an/2);const bx=ax*s,by=ay*s,bz=az*s;const [x,y,z,w]=q;q[0]=c*x+bx*w+by*z-bz*y;q[1]=c*y+by*w+bz*x-bx*z;q[2]=c*z+bz*w+bx*y-by*x;q[3]=c*w-bx*x-by*y-bz*z;const l=Math.hypot(q[0],q[1],q[2],q[3]);q[0]/=l;q[1]/=l;q[2]/=l;q[3]/=l;}
export const quat=()=>{const a=Math.random()*6.28,b=Math.random()*6.28,u=Math.random();const s=Math.sqrt(1-u),t=Math.sqrt(u);return [s*Math.sin(a),s*Math.cos(a),t*Math.sin(b),t*Math.cos(b)];};

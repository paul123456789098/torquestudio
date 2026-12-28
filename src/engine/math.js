// tiny column-major mat4 helpers
export const m4={
  id:()=>new Float32Array([1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1]),
  mul(a,b,o=new Float32Array(16)){for(let c=0;c<4;c++)for(let r=0;r<4;r++)o[c*4+r]=a[r]*b[c*4]+a[4+r]*b[c*4+1]+a[8+r]*b[c*4+2]+a[12+r]*b[c*4+3];return o},
  persp(fovy,asp,n,f){const t=1/Math.tan(fovy/2);return new Float32Array([t/asp,0,0,0,0,t,0,0,0,0,(f+n)/(n-f),-1,0,0,2*f*n/(n-f),0])},
  look(e,c,u=[0,1,0]){let z=nrm(sub(e,c)),x=nrm(crs(u,z)),y=crs(z,x);return new Float32Array([x[0],y[0],z[0],0,x[1],y[1],z[1],0,x[2],y[2],z[2],0,-dot(x,e),-dot(y,e),-dot(z,e),1])},
  trs(p=[0,0,0],e=[0,0,0],s=1){const[cx,sx,cy,sy,cz,sz]=[Math.cos(e[0]),Math.sin(e[0]),Math.cos(e[1]),Math.sin(e[1]),Math.cos(e[2]),Math.sin(e[2])];const S=Array.isArray(s)?s:[s,s,s];
    // R = Ry * Rx * Rz
    const r=[cy*cz+sy*sx*sz,cx*sz,-sy*cz+cy*sx*sz, -cy*sz+sy*sx*cz,cx*cz,sy*sz+cy*sx*cz, sy*cx,-sx,cy*cx];
    return new Float32Array([r[0]*S[0],r[1]*S[0],r[2]*S[0],0,r[3]*S[1],r[4]*S[1],r[5]*S[1],0,r[6]*S[2],r[7]*S[2],r[8]*S[2],0,p[0],p[1],p[2],1])},
  inv(m,o=new Float32Array(16)){const a=m,b00=a[0]*a[5]-a[1]*a[4],b01=a[0]*a[6]-a[2]*a[4],b02=a[0]*a[7]-a[3]*a[4],b03=a[1]*a[6]-a[2]*a[5],b04=a[1]*a[7]-a[3]*a[5],b05=a[2]*a[7]-a[3]*a[6],b06=a[8]*a[13]-a[9]*a[12],b07=a[8]*a[14]-a[10]*a[12],b08=a[8]*a[15]-a[11]*a[12],b09=a[9]*a[14]-a[10]*a[13],b10=a[9]*a[15]-a[11]*a[13],b11=a[10]*a[15]-a[11]*a[14];let d=b00*b11-b01*b10+b02*b09+b03*b08-b04*b07+b05*b06;d=1/d;
    o[0]=(a[5]*b11-a[6]*b10+a[7]*b09)*d;o[1]=(a[2]*b10-a[1]*b11-a[3]*b09)*d;o[2]=(a[13]*b05-a[14]*b04+a[15]*b03)*d;o[3]=(a[10]*b04-a[9]*b05-a[11]*b03)*d;o[4]=(a[6]*b08-a[4]*b11-a[7]*b07)*d;o[5]=(a[0]*b11-a[2]*b08+a[3]*b07)*d;o[6]=(a[14]*b02-a[12]*b05-a[15]*b01)*d;o[7]=(a[8]*b05-a[10]*b02+a[11]*b01)*d;o[8]=(a[4]*b10-a[5]*b08+a[7]*b06)*d;o[9]=(a[1]*b08-a[0]*b10-a[3]*b06)*d;o[10]=(a[12]*b04-a[13]*b02+a[15]*b00)*d;o[11]=(a[9]*b02-a[8]*b04-a[11]*b00)*d;o[12]=(a[5]*b07-a[4]*b09-a[6]*b06)*d;o[13]=(a[0]*b09-a[1]*b07+a[2]*b06)*d;o[14]=(a[13]*b01-a[12]*b03-a[14]*b00)*d;o[15]=(a[8]*b03-a[9]*b01+a[10]*b00)*d;return o},
  pt(m,v){const w=m[3]*v[0]+m[7]*v[1]+m[11]*v[2]+m[15];return[(m[0]*v[0]+m[4]*v[1]+m[8]*v[2]+m[12])/w,(m[1]*v[0]+m[5]*v[1]+m[9]*v[2]+m[13])/w,(m[2]*v[0]+m[6]*v[1]+m[10]*v[2]+m[14])/w]},
  dir(m,v){return[m[0]*v[0]+m[4]*v[1]+m[8]*v[2],m[1]*v[0]+m[5]*v[1]+m[9]*v[2],m[2]*v[0]+m[6]*v[1]+m[10]*v[2]]},
  // world->local rotation as mat3 (for rotation+uniform scale)
  rot3inv(m){const s=Math.hypot(m[0],m[1],m[2]);return new Float32Array([m[0]/s,m[4]/s,m[8]/s,m[1]/s,m[5]/s,m[9]/s,m[2]/s,m[6]/s,m[10]/s])},
};
export const sub=(a,b)=>[a[0]-b[0],a[1]-b[1],a[2]-b[2]],add=(a,b)=>[a[0]+b[0],a[1]+b[1],a[2]+b[2]],mulS=(a,s)=>[a[0]*s,a[1]*s,a[2]*s],dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],crs=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],nrm=a=>{const l=Math.hypot(...a)||1;return[a[0]/l,a[1]/l,a[2]/l]};
export const clamp=(x,a=0,b=1)=>x<a?a:x>b?b:x,lerp=(a,b,t)=>a+(b-a)*t,mix3=(a,b,t)=>[lerp(a[0],b[0],t),lerp(a[1],b[1],t),lerp(a[2],b[2],t)],ss=(a,b,x)=>{const t=clamp((x-a)/(b-a));return t*t*(3-2*t)},lin=(a,b,x)=>clamp((x-a)/(b-a));
export const io=t=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2,outC=t=>1-Math.pow(1-t,3),inC=t=>t*t*t,outE=t=>t>=1?1:1-Math.pow(2,-10*t);
export const hash=i=>{const s=Math.sin(i*127.1+3.3)*43758.5453;return s-Math.floor(s)};
export const hex=(h,k=1)=>{h=h.replace('#','');return[0,2,4].map(i=>{const x=parseInt(h.slice(i,i+2),16)/255;return(x<=.04045?x/12.92:Math.pow((x+.055)/1.055,2.4))*k})};
/** critically damped follower */
export class Spring{constructor(v=0,w=9){this.x=v;this.t=v;this.v=0;this.w=w}step(dt){dt=Math.min(dt,.05);const w=this.w,e=Math.exp(-w*dt),d=this.x-this.t,a=this.v+w*d;this.x=this.t+(d+a*dt)*e;this.v=(this.v-w*a*dt)*e;return this}get rest(){return Math.abs(this.x-this.t)<2e-4&&Math.abs(this.v)<2e-3}snap(v){this.x=this.t=v;this.v=0}}

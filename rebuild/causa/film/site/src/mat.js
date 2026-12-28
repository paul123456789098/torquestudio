// matrices are 12 numbers: three rows of four, the last row is always 0 0 0 1
export const mul=(A,B)=>{const o=new Float64Array(12);for(let r=0;r<3;r++)for(let c=0;c<4;c++)o[r*4+c]=A[r*4]*B[c]+A[r*4+1]*B[4+c]+A[r*4+2]*B[8+c]+(c===3?A[r*4+3]:0);return o};
export const inv=M=>{ // rigid or not
  const [a,b,c,x,d,e,f,y,g,h,i,z]=M, A=e*i-f*h,B=f*g-d*i,C=d*h-e*g, k=1/(a*A+b*B+c*C), o=[A*k,(c*h-b*i)*k,(b*f-c*e)*k,0,B*k,(a*i-c*g)*k,(c*d-a*f)*k,0,C*k,(b*g-a*h)*k,(a*e-b*d)*k,0];
  o[3]=-(o[0]*x+o[1]*y+o[2]*z);o[7]=-(o[4]*x+o[5]*y+o[6]*z);o[11]=-(o[8]*x+o[9]*y+o[10]*z);return o};
export const quat=M=>{const m=[M[0],M[1],M[2],M[4],M[5],M[6],M[8],M[9],M[10]],t=m[0]+m[4]+m[8];let s;
  if(t>0){s=Math.sqrt(t+1)*2;return[(m[7]-m[5])/s,(m[2]-m[6])/s,(m[3]-m[1])/s,s/4]}
  if(m[0]>m[4]&&m[0]>m[8]){s=Math.sqrt(1+m[0]-m[4]-m[8])*2;return[s/4,(m[1]+m[3])/s,(m[2]+m[6])/s,(m[7]-m[5])/s]}
  if(m[4]>m[8]){s=Math.sqrt(1+m[4]-m[0]-m[8])*2;return[(m[1]+m[3])/s,s/4,(m[5]+m[7])/s,(m[2]-m[6])/s]}
  s=Math.sqrt(1+m[8]-m[0]-m[4])*2;return[(m[2]+m[6])/s,(m[5]+m[7])/s,s/4,(m[3]-m[1])/s]};
export const rot=(q,x=0,y=0,z=0)=>{const[a,b,c,w]=q;return[1-2*(b*b+c*c),2*(a*b-c*w),2*(a*c+b*w),x,2*(a*b+c*w),1-2*(a*a+c*c),2*(b*c-a*w),y,2*(a*c-b*w),2*(b*c+a*w),1-2*(a*a+b*b),z]};
export const slerp=(p,q,t)=>{let d=p[0]*q[0]+p[1]*q[1]+p[2]*q[2]+p[3]*q[3],s=1;if(d<0){d=-d;s=-1}let a=1-t,b=t*s;if(d<.9995){const o=Math.acos(d),k=1/Math.sin(o);a=Math.sin((1-t)*o)*k;b=Math.sin(t*o)*k*s}const r=[0,1,2,3].map(i=>p[i]*a+q[i]*b),l=1/Math.hypot(...r);return r.map(v=>v*l)};
export const mixM=(A,B,t)=>{if(t<=0)return A;if(t>=1)return B;return rot(slerp(quat(A),quat(B),t),A[3]+(B[3]-A[3])*t,A[7]+(B[7]-A[7])*t,A[11]+(B[11]-A[11])*t)};
export const flip=M=>[M[0],M[1],-M[2],M[3],M[4],M[5],-M[6],M[7],-M[8],-M[9],M[10],-M[11]]; // the same thing in the mirror of the water
export const I=[1,0,0,0,0,1,0,0,0,0,1,0];
export const clamp=(x,a=0,b=1)=>x<a?a:x>b?b:x, mix=(a,b,t)=>a+(b-a)*t, ss=(a,b,x)=>{x=clamp((x-a)/(b-a));return x*x*(3-2*x)};

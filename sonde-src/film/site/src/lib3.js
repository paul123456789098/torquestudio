// small matrices, column major. World: x right, y forward, z up, metres
export const mul=(a,b)=>{const o=new Float32Array(16);for(let c=0;c<4;c++)for(let r=0;r<4;r++){let s=0;for(let k=0;k<4;k++)s+=a[k*4+r]*b[c*4+k];o[c*4+r]=s}return o};
export const inv=m=>{// rigid
  const o=new Float32Array(16);for(let r=0;r<3;r++)for(let c=0;c<3;c++)o[c*4+r]=m[r*4+c];for(let r=0;r<3;r++)o[12+r]=-(m[r*4]*m[12]+m[r*4+1]*m[13]+m[r*4+2]*m[14]);o[15]=1;return o};
export const fromBlender=(rows,u)=>{const o=new Float32Array(16);for(let r=0;r<4;r++)for(let c=0;c<4;c++)o[c*4+r]=rows[r][c];o[12]*=u;o[13]*=u;o[14]*=u;return o};
export const quat=m=>{const t=m[0]+m[5]+m[10];let x,y,z,w,s;if(t>0){s=Math.sqrt(t+1)*2;w=s/4;x=(m[6]-m[9])/s;y=(m[8]-m[2])/s;z=(m[1]-m[4])/s}else if(m[0]>m[5]&&m[0]>m[10]){s=Math.sqrt(1+m[0]-m[5]-m[10])*2;w=(m[6]-m[9])/s;x=s/4;y=(m[1]+m[4])/s;z=(m[8]+m[2])/s}else if(m[5]>m[10]){s=Math.sqrt(1+m[5]-m[0]-m[10])*2;w=(m[8]-m[2])/s;x=(m[1]+m[4])/s;y=s/4;z=(m[6]+m[9])/s}else{s=Math.sqrt(1+m[10]-m[0]-m[5])*2;w=(m[1]-m[4])/s;x=(m[8]+m[2])/s;y=(m[6]+m[9])/s;z=s/4}return[x,y,z,w]};
export const qmul=(a,b)=>[a[3]*b[0]+a[0]*b[3]+a[1]*b[2]-a[2]*b[1],a[3]*b[1]-a[0]*b[2]+a[1]*b[3]+a[2]*b[0],a[3]*b[2]+a[0]*b[1]-a[1]*b[0]+a[2]*b[3],a[3]*b[3]-a[0]*b[0]-a[1]*b[1]-a[2]*b[2]];
export const qnlerp=(a,b,t)=>{const d=a[0]*b[0]+a[1]*b[1]+a[2]*b[2]+a[3]*b[3]<0?-1:1,o=a.map((v,i)=>v*(1-t)+b[i]*t*d),l=Math.hypot(...o);return o.map(v=>v/l)};
export const compose=(q,p)=>{const[x,y,z,w]=q;return new Float32Array([1-2*(y*y+z*z),2*(x*y+z*w),2*(x*z-y*w),0,2*(x*y-z*w),1-2*(x*x+z*z),2*(y*z+x*w),0,2*(x*z+y*w),2*(y*z-x*w),1-2*(x*x+y*y),0,p[0],p[1],p[2],1])};
export const unpackz=async(buf)=>{const d=new DataView(buf),w=d.getUint16(0,true),h=d.getUint16(2,true),n=d.getUint16(4,true),mx=d.getFloat32(8,true);const s=new Response(new Blob([buf.slice(12)]).stream().pipeThrough(new DecompressionStream('deflate-raw')));const a=new Uint8Array(await s.arrayBuffer());const ex=new Uint16Array(a.buffer.slice(0,n*2)),lo=a.subarray(n*2),q=new Int32Array(w*h);let e=0;
  for(let y=0,i=0;y<h;y++)for(let x=0;x<w;x++,i++){let u=lo[i];if(u===255)u=ex[e++];const r=u&1?-(u+1>>1):u>>1;const p=x&&y?q[i-1]+q[i-w]-q[i-w-1]:x?q[i-1]:y?q[i-w]:0;q[i]=p+r}const id=d.getUint16(6,true)?a.subarray(n*2+w*h,n*2+w*h*2):null;return{w,h,q,mx,id}};

export const unpacke=async b=>({h:new Uint32Array(b.slice(0,20)),a:new Uint8Array(await new Response(new Blob([b.slice(20)]).stream().pipeThrough(new DecompressionStream('deflate-raw'))).arrayBuffer())});

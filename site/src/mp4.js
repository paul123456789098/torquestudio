// the smallest possible reader for our own film files: one video track, plain sample tables
// the head of the file comes first, so frames can be taken out while the rest is still on its way: h.u8 holds what has arrived
export function headEnd(u8,n){if(n<16)return 0;const d=new DataView(u8.buffer);let a=0;while(a+8<=n){const s=d.getUint32(a);if(String.fromCharCode(u8[a+4],u8[a+5],u8[a+6],u8[a+7])==='moov')return a+s;if(s<8)return -1;a+=s;}return 0;}
export function mp4(h,end){const u8=h.u8,d=new DataView(u8.buffer),r={};const str=o=>String.fromCharCode(u8[o],u8[o+1],u8[o+2],u8[o+3]);
 const walk=(a,b)=>{while(a<b-7){let n=d.getUint32(a),h=8;const t=str(a+4);if(n===1){n=Number(d.getBigUint64(a+8));h=16;}if(n<8)break;const s=a+h,e=a+n;
  if(/^(moov|trak|mdia|minf|stbl)$/.test(t))walk(s,e);else if(t==='stsd'){const q=s+8;r.w=d.getUint16(q+32);r.h=d.getUint16(q+34);walk(q+86,q+d.getUint32(q));}else if(t==='avcC')r.desc=u8.slice(s,e);
  else if(t==='stsz'){const k=d.getUint32(s+4),m=d.getUint32(s+8);r.size=Array.from({length:m},(_,i)=>k||d.getUint32(s+12+i*4));}else if(t==='stco')r.co=Array.from({length:d.getUint32(s+4)},(_,i)=>d.getUint32(s+8+i*4));else if(t==='co64')r.co=Array.from({length:d.getUint32(s+4)},(_,i)=>Number(d.getBigUint64(s+8+i*8)));
  else if(t==='stsc')r.sc=Array.from({length:d.getUint32(s+4)},(_,i)=>[d.getUint32(s+8+i*12),d.getUint32(s+12+i*12)]);else if(t==='stss')r.key=new Set(Array.from({length:d.getUint32(s+4)},(_,i)=>d.getUint32(s+8+i*4)-1));a+=n;}};walk(0,end);
 const off=[];let k=0;for(let c=0;c<r.co.length;c++){let n=r.sc[0][1];for(const [f,m] of r.sc)if(c+1>=f)n=m;let o=r.co[c];for(let i=0;i<n&&k<r.size.length;i++){off.push(o);o+=r.size[k++];}}
 const hx=b=>b.toString(16).padStart(2,'0');return {codec:'avc1.'+hx(r.desc[1])+hx(r.desc[2])+hx(r.desc[3]),desc:r.desc,w:r.w,h:r.h,n:r.size.length,key:i=>!r.key||r.key.has(i),data:i=>h.u8.subarray(off[i],off[i]+r.size[i]),end:i=>off[i]+r.size[i]};}

// the reel: compressed pictures in, textures out. Keeps what is near the place we are at
import {LEN} from './plan.js';
export const PT=process.env.PHONE, W=PT?896:2112,H=PT?1792:1152,DW=PT?224:528,DH=PT?448:288,AR=PT?2:1152/2112; const HOLD=PT?30:40; export const CODEC=PT?'avc1.640032':'av01.0.12M.10';
const inflate=async b=>new Uint8Array(await new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream('deflate'))).arrayBuffer());
function ivf(b){ const v=new DataView(b.buffer,b.byteOffset,b.byteLength),out=[]; let p=v.getUint16(6,true); while(p<b.byteLength){const n=v.getUint32(p,true);out.push(b.subarray(p+12,p+12+n));p+=12+n} return out }
const isKey=c=>{ if(PT){ for(let i=0;i<Math.min(c.length-4,4000);i++)if(c[i]===0&&c[i+1]===0&&c[i+2]===1){const t=c[i+3]&31;if(t===5)return true;if(t===1)return false} return false } let p=0; while(p<c.length){const h=c[p],t=h>>3&15;let q=p+1;if(h&4)q++;let n=0;if(h&2){for(let i=0;i<8;i++){const x=c[q++];n|=(x&127)<<(i*7);if(!(x&128))break}}if(t===1)return true;if(t!==2)return false;p=q+n} return false };
export class Reel{
  constructor(gl,shots,wake){ this.gl=gl;this.wake=wake;this.F=[];this.shots=shots;this.tex=new Map();this.free=[];this.busy=null;this.near=[];this.count=0;let g=0;
    for(const s of shots){ s.base=g; s.n=s.meta.length; s.at={}; s.meta.forEach((m,i)=>s.at[m.k]=i); s.N=LEN[s.name]||s.meta[s.n-1].k+1; s.meta.forEach((m,i)=>this.F.push({g:g+i,s,i,m})); g+=s.n } this.n=g;
    this.dec=new VideoDecoder({output:f=>this.out(f),error:e=>{console.error('film',e);this.dead=true}}); this.cfg={codec:CODEC,codedWidth:W,codedHeight:H,optimizeForLatency:true,hardwareAcceleration:'no-preference',colorSpace:{primaries:'bt709',transfer:'iec61966-2-1',matrix:'bt709',fullRange:false}}; this.dec.configure(this.cfg) }
  async open(s){ if(s.ready)return s.ready; return s.ready=(async()=>{ const [a,b]=await Promise.all([s.ivf(),s.trk()]); s.ch=ivf(a); s.key=[]; s.ch.forEach((c,i)=>{if(isKey(c))s.key.push(i)}); s.raw=b; s.data=[]; s.pos=[]; const v=new DataView(b.buffer,b.byteOffset),n=v.getUint32(0,true); let p=4+4*n; for(let i=0;i<n;i++){const l=v.getUint32(4+4*i,true);s.pos.push([p,l]);p+=l} s.live=true; this.unpack(s) })() }
  async unpack(s){ let c0=null,l0=null; const N=DW*DH; // where everything is, picture after picture
    for(let i=0;i<s.n;i++){ const[p,l]=s.pos[i],r=await inflate(s.raw.subarray(p+1,p+l)),o=new Uint8Array(N*4); const c=new Uint8Array(N),L=new Uint16Array(N);
      if(s.raw[p]===0)for(let y=0,q=0;y<DH;y++){let a=0,b=0;for(let x=0;x<DW;x++,q++){a=a+r[q]&255;b=b+(r[N+q]|r[2*N+q]<<8)&65535;c[q]=a;L[q]=b}}
      else for(let q=0;q<N;q++){c[q]=c0[q]^r[q];L[q]=l0[q]+(r[N+q]|r[2*N+q]<<8)&65535}
      for(let q=0,k=0;q<N;q++){o[k++]=c[q];o[k++]=L[q]&255;o[k++]=L[q]>>8;o[k++]=255} s.data[i]=o;c0=c;l0=L; const e=this.tex.get(s.base+i); if(e&&!e.d)this.putData(e,o); if(i%4===3)await 0; this.wake() }
  }
  slot(){ const gl=this.gl; if(this.free.length)return this.free.pop(); if(this.count<HOLD){ this.count++; const mk=(f,w,h,l)=>{const t=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,t);gl.texStorage2D(gl.TEXTURE_2D,1,f,w,h);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,l);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,l);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);return t}; return{c:mk(gl.RGBA8,W,H,gl.LINEAR),q:mk(gl.RGBA8UI,DW,DH,gl.NEAREST)} }
    let w=null,wd=-1; for(const[g,e]of this.tex){const d=this.rank(g);if(d>wd){wd=d;w=g}} if(w===null)return null; const e=this.tex.get(w); this.tex.delete(w); return e }
  rank(g){ const i=this.near.indexOf(g); return i<0?1e4+Math.abs(g-(this.near[0]||0)):i }
  putData(e,o){ const gl=this.gl; gl.bindTexture(gl.TEXTURE_2D,e.q); gl.texSubImage2D(gl.TEXTURE_2D,0,0,0,DW,DH,gl.RGBA_INTEGER,gl.UNSIGNED_BYTE,o); e.d=true }
  out(f){ const g=f.timestamp; this.pend--; if(this.tex.has(g)||(this.near.length&&this.rank(g)>=HOLD-1)){f.close();return this.pump()} const e=this.slot(),gl=this.gl; if(!e){f.close();return} gl.bindTexture(gl.TEXTURE_2D,e.c); this.paint(f); f.close(); e.d=false; this.tex.set(g,e); const o=this.F[g],d=o.s.data&&o.s.data[o.i]; if(d)this.putData(e,d); this.wake(); this.pump() }
  paint(f){ const gl=this.gl; if(!this.slow){ try{ gl.texSubImage2D(gl.TEXTURE_2D,0,0,0,gl.RGBA,gl.UNSIGNED_BYTE,f); return }catch(_){ this.slow=new OffscreenCanvas(W,H).getContext('2d',{alpha:false}) } } this.slow.drawImage(f,0,0,W,H); gl.texSubImage2D(gl.TEXTURE_2D,0,0,0,gl.RGBA,gl.UNSIGNED_BYTE,this.slow.canvas) } // some browsers will not take a picture straight from the decoder
  has(g){ const e=this.tex.get(g); return !!(e&&e.d) }
  want(list){ this.near=list; this.pump() } // global numbers, the most needed first
  pump(){ if(this.dead)return; this.pend=this.pend||0; if(this.pend>5)return;
    if(this.job){ const j=this.job; while(this.pend<6&&j.i<j.end){ this.dec.decode(new EncodedVideoChunk({type:j.s.key.includes(j.i)?'key':'delta',timestamp:j.s.base+j.i,data:j.s.ch[j.i]})); j.i++; this.pend++ } if(j.i>=j.end){ this.job=null; this.dec.flush().then(()=>this.pump()).catch(()=>{}) } return }
    for(const g of this.near.slice(0,HOLD-1)){ if(this.tex.has(g))continue; const o=this.F[g]; if(!o.s.live){this.open(o.s).then(()=>this.pump());continue} const K=o.s.key; let a=0; for(const k of K)if(k<=o.i)a=k; let e=K.find(k=>k>o.i)??o.s.n; let last=o.i; for(let q=o.i;q<e;q++)if(this.near.includes(o.s.base+q))last=q; this.job={s:o.s,i:a,end:last+1}; return this.pump() } }
}

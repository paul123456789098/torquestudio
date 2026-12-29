// a strip of film under the visitor's hand: any frame of it can be asked for at any moment
import {mp4,headEnd} from './mp4.js';import {G,tex,put,pair,kill} from './gl.js';
export const env={max:18,phone:false};
export class Reel{
 constructor(name,o){Object.assign(this,{name,o,frames:o.frames,tx:new Map(),free:[],next:-1,fly:new Set(),t:0,seen:0});}
 load(){return this.p||=(async()=>{if(this.o.two){/* one file: the bytes are already here, in two films */const [a,b]=[this.o.two(0),this.o.two(1)];this.vm=mp4({u8:b},b.length);this.have=a.length;this.half=new Map();await this.head({u8:a},a.length);this.done=true;return;}const r=await fetch(this.o.url);if(!r.ok)throw new Error(this.name+' '+r.status);const live='VideoDecoder' in window&&!env.noVD&&r.body&&!this.o.url.startsWith('data:'),h={u8:null};
  if(!live){h.u8=new Uint8Array(await r.arrayBuffer());this.have=h.u8.length;await this.head(h,this.have);}
  else{h.u8=new Uint8Array((+r.headers.get('content-length')||4e6)+64);let n=0;const q=r.body.getReader();for(;;){const {done,value:b}=await q.read();if(done)break;if(n+b.length>h.u8.length){const g=new Uint8Array(Math.max(h.u8.length*2,n+b.length));g.set(h.u8.subarray(0,n));h.u8=g;}h.u8.set(b,n);n+=b.length;this.have=n;if(!this.v){const e=headEnd(h.u8,n);if(e>0&&n>=e)await this.head(h,e);}}if(!this.v)throw new Error(this.name+' is not a film');}
  this.done=true;})().catch(e=>{this.fail=e;this.p=null;this.on=false;this.v=null;this.tries=(this.tries||0)+1;});}
 async head(h,end){this.v=mp4(h,end);this.n=this.v.n;await this.open();this.on=true;}
 // has this frame arrived
 here(i){return !!this.v&&this.v.end(i)<=this.have;}
 async open(){const v=this.v;if('VideoDecoder' in window&&!env.noVD){const c={codec:v.codec,codedWidth:v.w,codedHeight:v.h,...(v.desc?{description:v.desc}:{}),optimizeForLatency:true};const s=await VideoDecoder.isConfigSupported(c).catch(()=>null);if(s&&s.supported){this.cfg=c;if(this.vm){const v=this.vm,c2={codec:v.codec,codedWidth:v.w,codedHeight:v.h,optimizeForLatency:true},q=await VideoDecoder.isConfigSupported(c2).catch(()=>null);if(!q||!q.supported)throw new Error('codec');this.cfg2=c2;}this.mk();return;}}if(this.vm)throw new Error('codec');
  const e=document.createElement('video');e.muted=true;e.playsInline=true;e.preload='auto';e.src=this.o.url;this.vid=e;await new Promise((ok,no)=>{e.onloadeddata=ok;e.onerror=()=>no(new Error('video'));e.load();setTimeout(ok,6000);});e.play().then(()=>e.pause()).catch(()=>{});}
 mk(){this.next=-1;this.fly.clear();this.dec=new VideoDecoder({output:f=>this.vm?this.part(f,0):this.got(f),error:e=>{this.err=(this.err||0)+1;this.last=e;if(this.err<4)setTimeout(()=>{try{this.mk();}catch(_){ }},50);}});this.dec.configure(this.cfg);if(this.vm){this.drop2();const f2=this.dec;this.dec2=new VideoDecoder({output:f=>this.part(f,1),error:e=>{this.last=e;}});this.dec2.configure(this.cfg2);}}
 feed(s){const c=(v,d)=>d.decode(new EncodedVideoChunk({type:v.key(s)?'key':'delta',timestamp:s*1000,duration:1000,data:v.data(s)}));c(this.v,this.dec);if(this.vm)c(this.vm,this.dec2);}
 busy_(){return this.dec.decodeQueueSize+(this.vm?this.dec2.decodeQueueSize:0);}
 push(){this.dec.flush().catch(()=>{});if(this.vm)this.dec2.flush().catch(()=>{});}
 drop2(){if(this.half)for(const q of this.half.values())for(const f of q)f&&f.close();this.half&&this.half.clear();}
 // the picture and its map come from two decoders, a frame is a frame when both are here
 part(f,k){const i=Math.round(f.timestamp/1000);let q=this.half.get(i);if(!q)this.half.set(i,q=[null,null]);if(q[k])q[k].close();q[k]=f;if(!q[0]||!q[1])return;this.half.delete(i);this.fly.delete(i);this.seen=performance.now();if(!this.tx.has(i)&&this.near(i))this.keep(i,q);q[0].close();q[1].close();}
 got(f){const i=Math.round(f.timestamp/1000);this.fly.delete(i);this.seen=performance.now();if(!this.tx.has(i)&&this.near(i))this.keep(i,f);f.close();}
 gap(i){const d=Math.abs(i-this.t);return this.loop?Math.min(d,this.n-d):d;}
 near(i){return this.gap(i)<=env.max*.8;}
 keep(i,src){if(G().isContextLost())return;let x=this.free.pop();if(!x&&this.tx.size>=env.max){let far=-1,d=-1;for(const k of this.tx.keys()){const e=this.gap(k);if(e>d){d=e;far=k;}}if(d<=this.gap(i))return;x=this.tx.get(far);this.tx.delete(far);}x||=tex(1,1,{src:1});Array.isArray(src)?pair(x,src,this.o.cw||this.o.w,this.o.th,this.o.dy):put(x,src);this.tx.set(i,x);}
 // index on the strip for a film frame
 at(f){const a=this.frames;let lo=0,hi=a.length-1;if(f<=a[0])return 0;if(f>=a[hi])return hi;while(hi-lo>1){const m=(lo+hi)>>1;a[m]<=f?lo=m:hi=m;}return lo+(f-a[lo])/(a[hi]-a[lo]);}
 key(i){while(i>0&&!this.v.key(i))i--;return i;}
 want(t,dir=1,loop=false){if(!this.on)return;this.t=t;this.loop=loop;const a=Math.floor(t),n=this.n,L=[a,loop?(a+1)%n:Math.min(n-1,a+1)],P=env.phone?4:7;for(let k=1;k<=P;k++){let q=dir>=0?a+1+k:a-k;if(loop)q=(q+n)%n;if(q>=0&&q<n)L.push(q);}
  // and a little behind: the hand turns the time back too
  if(!loop)for(let k=1;k<=(env.phone?1:2);k++){const q=dir>=0?a-k:a+1+k;if(q>=0&&q<n)L.push(q);}
  if(this.vid)return this.seek(L);const d=this.dec;if(!d||d.state!=='configured')return;let guard=0;
  while(d.decodeQueueSize<5&&guard++<12){const m=L.find(i=>!this.tx.has(i)&&!this.fly.has(i)&&this.here(i));if(m===undefined)break;const k=this.key(m);let s=this.next>=0&&k<=this.next&&m>=this.next?this.next:k;for(;s<=m;s++){this.fly.add(s);this.feed(s);}this.next=m+1;this.fed=performance.now();}
  if(this.fly.size&&!this.busy_()&&performance.now()-Math.max(this.fed||0,this.seen)>120){this.fly.clear();this.next=-1;this.push();this.fed=performance.now();}}
 seek(L){const v=this.vid;if(this.busy&&performance.now()-this.busy<700)return;const m=L.slice(0,4).find(i=>!this.tx.has(i));if(m===undefined)return;this.busy=performance.now();const done=()=>{v.onseeked=null;if(v.requestVideoFrameCallback){let k=0;const go=()=>{if(k++)return;this.keep(m,v);this.busy=0;};v.requestVideoFrameCallback(go);setTimeout(go,60);}else{this.keep(m,v);this.busy=0;}};v.onseeked=done;v.currentTime=(m+.5)/24;}
 has(i){return this.tx.get(i);}
 best(t){let b=null,d=1e9;for(const [k,x] of this.tx){const e=this.loop?Math.min(Math.abs(k-t),this.n-Math.abs(k-t)):Math.abs(k-t);if(e<d){d=e;b=[k,x];}}return b;}
 drop(){for(const x of this.tx.values())kill(x);for(const x of this.free)kill(x);this.tx.clear();this.free=[];}
 rest(){if(this.tx.size>2){const k=[...this.tx.keys()].sort((a,b)=>Math.abs(a-this.t)-Math.abs(b-this.t));for(const i of k.slice(2)){kill(this.tx.get(i));this.tx.delete(i);}}for(const x of this.free)kill(x);this.free=[];}
}

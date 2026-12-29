// a reel: AV1 pictures that can be opened in any order, eight at a time, plus how everything moves between neighbours
const KEEP=5;
export class Reel{
  constructor(g,name,bytes){ const n=new DataView(bytes.buffer,bytes.byteOffset,4).getUint32(0,true); this.name=name; this.g=g; this.h=JSON.parse(new TextDecoder().decode(bytes.subarray(4,4+n))); this.b=bytes.subarray(4+n); const h=this.h; this.n=h.n; this.key=h.key; this.S={f:{t:new Map(),gop:new Map(),dec:null,w:h.w,h:h.lay?h.h*2:h.h}}; if(h.p) this.S.p={t:new Map(),gop:new Map(),dec:null,w:h.pw,h:h.ph}; if(h.m) this.S.m={t:new Map(),gop:new Map(),dec:null,w:h.fw,h:h.fh}; if(h.d) this.S.d={t:new Map(),gop:new Map(),dec:null,w:h.dw,h:h.dh}; this.want=[]; this.tick=0; }
  part(p){ return this.b.subarray(p[0],p[0]+p[1]); }
  async open(){ const im=async p=>createImageBitmap(new Blob([this.part(p)],{type:'image/avif'}),{premultiplyAlpha:'none',colorSpaceConversion:'none'}); const [s,z]=await Promise.all([im(this.h.s),this.h.z?im(this.h.z):null]); this.small=this.g.image(s); this.dist=z?this.g.image(z):null; this.cols=this.h.cols; this.rows=Math.ceil(this.n/this.cols); }
  // where the small picture number i sits in its strip
  cell(i){ i=Math.max(0,Math.min(this.n-1,Math.round(i))); return [i%this.cols/this.cols,Math.floor(i/this.cols)/this.rows,1/this.cols,1/this.rows]; }
  frame(i){ return this.S.f.t.get(i); }
  flow(i){ return this.S.m&&this.S.m.t.get(i); }
  has(f){ const a=Math.floor(f),b=Math.min(this.n-1,Math.ceil(f)); return this.S.f.t.has(a)&&this.S.f.t.has(b)&&(a===b||!this.S.m||this.S.m.t.has(a)); }
  far(i){ return this.S.d&&this.S.d.t.get(i); }
  // the street without the runner
  street(i){ return this.S.p&&this.S.p.t.get(i); }
  // both neighbours and their distances, on a reel that goes round
  ring(f){ const a=((Math.floor(f)%this.n)+this.n)%this.n,b=(a+1)%this.n; return [a,b,['f','d','p'].every(k=>!this.S[k]||this.S[k].t.has(a)&&this.S[k].t.has(b))]; }
  // nearest picture that is already open
  near(f){ let r=-1,d=1e9; for(const k of this.S.f.t.keys()){ const e=Math.abs(k-f); if(e<d){d=e;r=k} } return r; }
  need(f,dir=1,ahead=1,round=false){ if(round){ const G=Math.ceil(this.n/this.key), m=x=>((x%G)+G)%G, [a,b]=this.ring(f), w=[Math.floor(a/this.key)], q=Math.floor(b/this.key); if(!w.includes(q)) w.push(q); for(let k=1;k<=ahead;k++){ const c=m((dir<0?w[0]:q)+k*(dir<0?-1:1)); if(!w.includes(c)) w.push(c); } this.want=w; this.tick++; for(const k in this.S) this.pump(k); return; } f=Math.max(0,Math.min(this.n-1,f)); const G=Math.ceil(this.n/this.key), a=Math.floor(f/this.key), b=Math.min(G-1,Math.floor(Math.min(this.n-1,Math.ceil(f))/this.key)); const w=[a]; if(b!==a) w.push(b); for(let k=1;k<=ahead;k++){ const c=(dir<0?a:b)+k*(dir<0?-1:1); if(c>=0&&c<G) w.push(c); } this.want=w; this.tick++; for(const k in this.S) this.pump(k); }
  pump(k){ const s=this.S[k], list=this.h[k]; for(const g of this.want){ if(g*this.key>=list.length) continue; const q=s.gop.get(g); if(q){ q.use=this.tick; continue; } let busy=0; for(const v of s.gop.values()) if(!v.ok) busy++; if(busy>1) break; const o={ok:false,use:this.tick,at:g}; s.gop.set(g,o); this.decode(k,g).then(()=>{o.ok=true; this.trim(k); this.onload&&this.onload()},e=>{ s.gop.delete(g); if(s.dec&&s.dec.state!=='closed') try{ s.dec.close(); }catch(x){} s.dec=null; if(e&&e.name==='AbortError') return; this.err=(this.err||0)+1; if(this.err===1) Reel.soft=true; if(this.err===3){ Reel.plain=true; for(const v in this.S){ this.S[v].gop.clear(); this.S[v].dec=null; } } if(this.err<6) this.onload&&this.onload(); }); } }
  trim(k){ const s=this.S[k]; const old=[...s.gop.values()].filter(v=>v.ok&&!this.want.includes(v.at)).sort((a,b)=>b.use-a.use||0); while(s.gop.size>(this.h.lay?4:KEEP)&&old.length){ const v=old.pop(); s.gop.delete(v.at); for(let i=v.at*this.key;i<(v.at+1)*this.key;i++){ const t=s.t.get(i); if(t){ this.g.give(t); s.t.delete(i); } } } }
  async decode(k,g){ const s=this.S[k], list=this.h[k], a=g*this.key, b=Math.min(list.length,a+this.key); if(Reel.plain) return this.decodePlain(k,a,b);
    if(!s.dec||s.dec.state==='closed'){ s.dec=new VideoDecoder({output:f=>{ const i=Math.round(f.timestamp/1000); let t=s.t.get(i); if(!t){ t=this.g.take(s.w,s.h); s.t.set(i,t); } this.g.upload(t,f); f.close(); },error:e=>{ this.fault=String(e); }}); s.dec.configure({codec:s.w*s.h>2.3e6?'av01.0.12M.10':'av01.0.08M.10',codedWidth:s.w,codedHeight:s.h,optimizeForLatency:true,hardwareAcceleration:Reel.soft?'prefer-software':'no-preference'}); }
    for(let i=a;i<b;i++) s.dec.decode(new EncodedVideoChunk({type:i===a?'key':'delta',timestamp:i*1000,duration:1000,data:this.part(list[i])})); await s.dec.flush(); }
  // no video decoder here: only the first picture of every eight, opened as an ordinary image, stands in for the rest
  async decodePlain(k,a,b){ const s=this.S[k]; if(k!=='f'&&k!=='p') return; const m=await createImageBitmap(new Blob([avif(this.part(this.h[k][a]),s.w,s.h)],{type:'image/avif'}),{premultiplyAlpha:'none',colorSpaceConversion:'none'}); const t=this.g.take(s.w,s.h); this.g.upload(t,m); m.close(); s.t.set(a,t); }
  drop(){ for(const k in this.S){ const s=this.S[k]; for(const t of s.t.values()) this.g.give(t); s.t.clear(); s.gop.clear(); if(s.dec&&s.dec.state!=='closed') s.dec.close(); s.dec=null; } this.want=[]; }
}
Reel.plain=false; Reel.soft=false;
export async function probe(codec,w,h){ try{ if(typeof VideoDecoder==='undefined') throw 0; const r=await VideoDecoder.isConfigSupported({codec,codedWidth:w,codedHeight:h}); if(!r.supported) throw 0; }catch(e){ Reel.plain=true; } return !Reel.plain; }
// the smallest still image file around one AV1 key picture
function avif(tu,w,h){ let p=0,seq=null; const out=[]; while(p<tu.length){ const hd=tu[p],type=hd>>3&15,ext=hd>>2&1,sz=hd>>1&1; let q=p+1+ext,n=0,sh=0; if(sz){ let c; do{ c=tu[q++]; n|=(c&127)<<sh; sh+=7; }while(c&128); } else n=tu.length-q; if(type===1) seq=tu.subarray(p,q+n); if(type!==2) out.push(tu.subarray(p,q+n)); p=q+n; }
  let len=0; for(const o of out) len+=o.length; const data=new Uint8Array(len); let d=0; for(const o of out){ data.set(o,d); d+=o.length; }
  const u32=v=>[v>>>24&255,v>>>16&255,v>>>8&255,v&255],u16=v=>[v>>8&255,v&255],str=s=>[...s].map(c=>c.charCodeAt(0)); const box=(t,...b)=>{ const c=b.flat(); return [...u32(c.length+8),...str(t),...c]; }, full=(t,v,f,...b)=>box(t,[v,f>>16&255,f>>8&255,f&255],...b);
  const make=off=>{ const av1c=box('av1C',[0x81,8,0x4c,0],[...seq]); return [...box('ftyp',str('avif'),u32(0),str('avif'),str('mif1'),str('miaf')),...full('meta',0,0,full('hdlr',0,0,u32(0),str('pict'),u32(0),u32(0),u32(0),[0]),full('pitm',0,0,u16(1)),full('iloc',0,0,[0x44,0],u16(1),u16(1),u16(0),u16(1),u32(off),u32(len)),full('iinf',0,0,u16(1),full('infe',2,0,u16(1),u16(0),str('av01'),[0])),box('iprp',box('ipco',full('ispe',0,0,u32(w),u32(h)),full('pixi',0,0,[3,10,10,10]),av1c,box('colr',str('nclx'),u16(1),u16(13),u16(1),[0x80])),full('ipma',0,0,u32(1),u16(1),[4,1,2,0x83,4]))),...u32(len+8),...str('mdat')]; };
  const head=make(make(0).length); const r=new Uint8Array(head.length+len); r.set(head); r.set(data,head.length); return r; }

// shared: one GL context, workers, textures, organs, light and colour of the paper world
import {G} from './engine/gl.js';import {hex,nrm} from './engine/math.js';import {Body} from './stack.js';import {cloth} from './cloth.js';import {unmesh,Prop} from './mesh.js';import WORKER from 'virtual:worker';
export const fromB64=s=>{if(Uint8Array.fromBase64)return Uint8Array.fromBase64(s);const b=atob(s),n=b.length,u=new Uint8Array(n);for(let i=0;i<n;i++)u[i]=b.charCodeAt(i);return u};
const RAW={};export const raw=id=>{if(!RAW[id]){const e=document.getElementById('b-'+id);RAW[id]=fromB64(e.textContent.trim());e.remove()}return RAW[id]};
export const flat=a=>a.flat();
export const COL={book:['#2b4480','#76899c','#2c6c56','#93293f','#2c3039'],page:[[.86,.775,.62],[.89,.83,.70],[.87,.795,.655],[.885,.82,.685],[.90,.85,.735]],mark:['#14b4f2','#2f9e62','#f2b632','#d8402f','#3b4656']};
export class Ctx{
  constructor(){this.G=new G();this.q=[];this.jobs=new Map();this.id=0;this.bodies={};this.tx={};const n=Math.min(3,Math.max(1,(navigator.hardwareConcurrency||4)-1)),url=URL.createObjectURL(new Blob([WORKER],{type:'text/javascript'}));
    this.ws=Array.from({length:n},()=>{const w=new Worker(url);w.busy=false;w.onmessage=e=>{const{id,r,err}=e.data,j=this.jobs.get(id);this.jobs.delete(id);w.busy=false;this.pump();err?j.no(Error(err)):j.ok(r)};return w});
    this.cloth=cloth(this.G);this.none=this.G.tex({w:1,h:1,data:new Uint8Array([0,0,0,255])});this.white=this.G.tex({w:1,h:1,data:new Uint8Array([255,255,255,255])})}
  pump(){for(const w of this.ws)if(!w.busy&&this.q.length){const j=this.q.shift();w.busy=true;w.postMessage(j.m,j.tr)}}
  job(kind,o,tr=[]){return new Promise((ok,no)=>{const id=++this.id;this.jobs.set(id,{ok,no});this.q.push({m:{id,kind,...o},tr});this.pump()})}
  organ(name,opt={}){return this.bodies[name]||(this.bodies[name]=(async()=>{const o={...opt,prof:null},p=await this.job('organ',{bytes:raw(name),opt:o});p.tex=await this.G.arrSlow({w:p.size,h:p.size,d:p.n,data:p.F},name==='heart'?400:40);if(opt.dm)p.dm=opt.dm;if(opt.ex===false)p.ex=null;const b=new Body(this.G,p,opt.prof);if(opt.print!==false)b.inked=this.job('ink',{bytes:raw(name),opt:o}).then(async f=>{b.sh.ink=await this.G.arrSlow({w:p.size,h:p.size,d:p.n,data:f});b.sh.on&&b.sh.on();return b});return b})())}
  print(topic,font){return this.tx[topic]||(this.tx[topic]=(async()=>{const N=(window.devicePixelRatio||1)>1.4&&innerWidth>900?4096:2048;const b=await this.job('print',{opt:{N,topic,font}});const t=this.G.tex({data:b,fmt:'r8',wrap:'repeat',mip:true,aniso:16});b.close&&b.close();return t})())}
  art(name,opt){return this.job('art',{bytes:raw(name),opt})}
  mesh(name){return this.bodies['m-'+name]||(this.bodies['m-'+name]=unmesh(raw(name)).then(m=>new Prop(this.G,m)))}
}
/** the studio light; every stage starts from it */
export const lights=(o={})=>{const s=o.sky??1;return{uKeyD:nrm(o.keyD||[-34,25,34]),uKeyC:hex(o.keyH||'#fff1df',o.key??1.04),uKeyT:o.keyT??.21,uFillD:nrm(o.fillD||[40,5,26]),uFillC:hex('#dfeeff',o.fill??.27),uFrontD:nrm(o.frontD||[.15,.75,1]),uFrontC:hex('#fff6ea',o.front??0),uRingC:[.50,.93,1.12].map(v=>v*(o.ring??1)),uRingP:o.ringP||[0,13.4,-14],uRingR:o.ringR??10.2,uRingU:o.ringU||[1,0,0],uRingV:o.ringV||[0,1,0],uSkyC:hex('#f6faff',1.05*s),uHorC:(o.hor||[.06,.09,.12]).map(v=>v*s),uFloorC:(o.floor||[.20,.31,.42]).map(v=>v*s),uQ:1}};
export const paperU=(c,print,o={})=>({uPrint:print,uCloth:c.cloth,uExp:o.exp??1,uInkK:o.ink??1,uOpen:hex('#fff4e6',o.open??.9),uBook:flat(COL.book.map(h=>hex(h))),uPage:flat(COL.page),uMark:flat(COL.mark.map(h=>hex(h)))});

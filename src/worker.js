// heavy geometry off the main thread
import {prepare,prepareInk} from './stack.js';import {drawPrint} from './print.js';import {drawArt} from './art.js';
self.onmessage=async e=>{const{id,kind,bytes,opt}=e.data;try{if(kind==='organ'){const r=await prepare(bytes,opt);const tr=[r.V.buffer,r.ID.buffer,r.pts.buffer,r.F.buffer,r.has.buffer,r.ex.buffer];r.IS=r.IS.slice();r.IC=r.IC.slice();tr.push(r.IS.buffer,r.IC.buffer);self.postMessage({id,r},tr)}
  else if(kind==='ink'){const r=await prepareInk(bytes,opt);self.postMessage({id,r},[r.buffer])}
  else if(kind==='art'){const b=await drawArt(bytes,opt);self.postMessage({id,r:b},[b])}
  else if(kind==='print'){const f=new FontFace('Season',opt.font);await f.load();self.fonts.add(f);const b=await drawPrint(opt.N,opt.topic);self.postMessage({id,r:b},[b])}}catch(err){self.postMessage({id,err:String(err&&err.stack||err)})}};

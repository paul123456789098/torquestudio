// how much of the window the letter, its parts and the words ever take: node extents.js <path> <port>
const hx=require('./hx.js');const path=process.argv[2]||'/design-for-igaming/',port=+(process.argv[3]||8653),W=756,H=414;
(async()=>{const saas=/saas/.test(path);const p=await hx({path,port,w:W,h:H,
 hextra:[["stencil:st,antialias:true","stencil:st,antialias:false"]],
 extra:saas?[['vt.render(cs,Xn),o&&o.post&&o.post(Pt,gi)','(window.__X||(window.__X={at:vt,Wi:cs,fn:Xn,Ye,At:Pt,xi:gi}),window.__R?window.__R():vt.render(cs,Xn)),o&&o.post&&o.post(Pt,gi)']]:[]});
 await p.waitForFunction(()=>window.__X&&window.TQ&&TQ.looks,{timeout:120000});await p.waitForTimeout(2500);
 const r=await p.evaluate(async([W,H])=>{const X=__X,g=X.at.getContext();for(let k=0;k<X.Ye.length;k++){try{TQ.need(k)}catch(e){}for(let i=0;i<500&&X.Ye[k].stub;i++)await new Promise(r=>setTimeout(r,200))}
  window.__MANUAL=1;await new Promise(r=>setTimeout(r,600));window.__glc=null;
  const S=[...document.scripts].map(s=>s.textContent).find(t=>/TQ\.set\(S\[/.test(t));
  const buf=new Uint8Array(g.drawingBufferWidth*g.drawingBufferHeight*4),bw=g.drawingBufferWidth,bh=g.drawingBufferHeight;let cur=null;
  const K=X.Wi.children;window.__R=()=>{const v=K[0].visible;K[0].visible=false;X.at.setClearColor(0,0);X.at.render(X.Wi,X.fn);K[0].visible=v;g.readPixels(0,0,bw,bh,g.RGBA,g.UNSIGNED_BYTE,buf);let x0=bw,x1=-1,y0=bh,y1=-1;for(let y=0;y<bh;y++)for(let x=0,i=y*bw*4;x<bw;x++,i+=4)if(buf[i+3]>10||buf[i]+buf[i+1]+buf[i+2]>12){x<x0&&(x0=x);x>x1&&(x1=x);y<y0&&(y0=y);y>y1&&(y1=y)}if(cur&&x1>=0){cur[0]=Math.min(cur[0],x0/bw);cur[1]=Math.max(cur[1],(x1+1)/bw);cur[2]=Math.min(cur[2],1-(y1+1)/bh);cur[3]=Math.max(cur[3],1-y0/bh)}};
  const out=[];const f=c=>c.map(v=>(v*100).toFixed(1)).join(' ');const words=window.__WORDS||null;
  const go=(k)=>{const w=window.__SW?window.__SW[k]:null;w?TQ.set(w[0],w[1],w[2]):TQ.go(k)};
  for(let k=0;k<X.Ye.length;k++){cur=[1,0,1,0];go(k);TQ.step(1/18,32);const tr=f(cur);cur=[1,0,1,0];TQ.step(1/12,40);const idle=f(cur);cur=[1,0,1,0];TQ.click(.1,.3);TQ.step(1/18,50);const tap=f(cur);out.push(k+' change '+tr+' | rest '+idle+' | tap '+tap);await new Promise(r=>setTimeout(r,0))}
  return out.join('\n')},[W,H]);console.log('left right top bottom, % of the window\n'+r);console.log('errs',p.errs.slice(0,3));await p.browser_.close()})().catch(e=>{console.log(String(e).slice(0,500));process.exit(1)});

// Everything that is printed on the packs. Drawn live, so the name can change while you type.
export const C={teal:'#3ADDDD',ink:'#14104A',violet:'#7A34FF',lilac:'#B79CFF',peri:'#7DA6FF',amber:'#FFB938',white:'#FFFFFF',cream:'#F8F7FC',rose:'#FF8FB1'};
const F='Dela, "Dela Gothic One", sans-serif', P='Poppins, sans-serif', I='Inter, sans-serif';
export function fitName(c,name,w,h,maxLines=2,lh=.86){
  // best split into lines that gives the largest type
  const words=(name.trim()||' ').split(/\s+/); let best=null;
  const tryLines=L=>{ c.font='100px '+F; const m=Math.max(...L.map(s=>c.measureText(s).width)); const s=Math.min(w/m*100,h/((L.length-1)*lh+.98)); if(!best||s>best.s)best={s,L}; };
  tryLines([words.join(' ')]);
  if(maxLines>1)for(let i=1;i<words.length;i++){ tryLines([words.slice(0,i).join(' '),words.slice(i).join(' ')]); if(maxLines>2)for(let j=i+1;j<words.length;j++)tryLines([words.slice(0,i).join(' '),words.slice(i,j).join(' '),words.slice(j).join(' ')]); }
  return best;
}
export function drawName(c,name,x,y,w,h,color,{align='left',lines=2,lh=.86,valign='top',caret=false}={}){
  const b=fitName(c,name,w,h,lines,lh); c.font=b.s+'px '+F; c.fillStyle=color; c.textBaseline='alphabetic'; c.textAlign=align;
  const H=((b.L.length-1)*lh+.98)*b.s, y0=y+(valign=='middle'?(h-H)/2:valign=='bottom'?h-H:0)+.80*b.s, X=align=='center'?x+w/2:align=='right'?x+w:x;
  b.L.forEach((s,i)=>c.fillText(s,X,y0+i*lh*b.s));
  const last=b.L[b.L.length-1], lw=c.measureText(last).width, cx=(align=='center'?X+lw/2:align=='right'?X:X+lw)+b.s*.05, cy=y0+(b.L.length-1)*lh*b.s;
  return {size:b.s,cx,cy,H,lines:b.L};
}
/* a tint is dots of a stronger ink, the way presses do it. t: dot distance in label pixels */
const TT=new Map(); export function tint(c,a,b,cov=.5,t=6.4){ const id=a+b+cov+t; let m=TT.get(id); if(!m){ m=document.createElement('canvas'); m.width=m.height=96; const x=m.getContext('2d'); x.fillStyle=b; x.fillRect(0,0,96,96); x.fillStyle=a; const r=96*Math.sqrt(cov/2/Math.PI); for(const [i,j] of [[0,0],[96,0],[0,96],[96,96],[48,48]]){ x.beginPath(); x.arc(i,j,r,0,7); x.fill(); } TT.set(id,m); } const p=c.createPattern(m,'repeat'); p.setTransform(new DOMMatrix().rotate(17).scale(t/96)); return p; }
// flat ingredient shapes: hazelnut, cocoa bean, sugar cube, cocoa half-moon
export function shape(c,k,x,y,s,a,b){
  if(typeof b==='function')b=b(s); c.save(); c.translate(x,y); c.scale(s,s); c.fillStyle=a; c.beginPath();
  if(k=='nut'){ c.moveTo(0,-.56); c.bezierCurveTo(.12,-.36,.5,-.30,.5,.06); c.bezierCurveTo(.5,.36,.28,.5,0,.5); c.bezierCurveTo(-.28,.5,-.5,.36,-.5,.06); c.bezierCurveTo(-.5,-.30,-.12,-.36,0,-.56); c.fill(); c.fillStyle=b; c.beginPath(); c.moveTo(-.5,.06); c.bezierCurveTo(-.25,.16,.25,.16,.5,.06); c.bezierCurveTo(.5,.36,.28,.5,0,.5); c.bezierCurveTo(-.28,.5,-.5,.36,-.5,.06); c.fill(); }
  if(k=='bean'){ c.ellipse(0,0,.34,.52,.42,0,7); c.fill(); c.strokeStyle=b; c.lineWidth=.075; c.lineCap='round'; for(const d of[-.13,.03,.19]){ c.beginPath(); c.moveTo(d+.14,-.30); c.quadraticCurveTo(d+.02,0,d-.20,.30); c.stroke(); } }
  if(k=='cube'){ c.rect(-.44,-.44,.88,.88); c.fill(); c.fillStyle=b; c.beginPath(); c.moveTo(-.44,.44); c.lineTo(.44,-.44); c.lineTo(.44,.44); c.fill(); }
  if(k=='moon'){ c.arc(0,0,.5,0,7); c.fill(); c.fillStyle=b; c.beginPath(); c.arc(0,0,.5,Math.PI*.25,Math.PI*1.25); c.fill(); }
  c.restore();
}
export function barcode(c,x,y,w,h,ink,seed=7,n=90){
  // 90 bars, one per day of payment terms
  let s=seed; const r=()=>(s=(s*16807)%2147483647)/2147483647; const ws=[],gs=[]; for(let i=0;i<n;i++){ws.push([1,1,1,2,2,3][r()*6|0]);gs.push([1,1,2,2,3][r()*5|0])}
  const T=ws.reduce((a,b)=>a+b)+gs.reduce((a,b)=>a+b)-gs[n-1]; let X=x; c.fillStyle=ink; const u=w/T; for(let i=0;i<n;i++){ c.fillRect(X,y,ws[i]*u,h); X+=(ws[i]+gs[i])*u; }
}
const wrapText=(c,t,x,y,w,lh)=>{ let L='',n=0; for(const k of t.split(' ')){ if(L&&c.measureText(L+' '+k).width>w){c.fillText(L,x,y+n*lh);L=k;n++}else L=L?L+' '+k:k } c.fillText(L,x,y+n*lh); return y+(n+1)*lh };
const S=['nut','moon','cube','bean'];
/* wraparound jar label, 4096x916. Seam on the side: front centre u=.254, back centre u=.762 */
export function jarLabel(c,name,W=4096,H=916,o={}){
  const k=W/4096; c.save(); c.scale(k,k); c.fillStyle=C.teal; c.fillRect(0,0,4096,916);
  // frieze of ingredients runs round the whole jar
  const tk=(a,b,v)=>u=>tint(c,a,b,v,6.4/u),cols=[[C.violet,tk('#4313C4',C.violet,.42)],[C.amber,tk('#E27C00',C.amber,.42)],[C.white,tk('#B79CFF',C.white,.46)],[C.ink,tk('#4F45B8',C.ink,.36)]]; const y0=716,s=300;
  for(let i=-1;i<15;i++){ const a=cols[(i+8)%4]; shape(c,S[(i*3+9)%4],150+i*296,y0,s*.88,a[0],a[1]); }
  c.fillStyle=C.teal; c.fillRect(2330,0,1540,916);
  // front
  const r=drawName(c,name,1040-660,70,1320,470,C.ink,{align:'center',lines:2,valign:'middle'});
  c.font='600 40px '+P; c.fillStyle=C.ink; c.textAlign='center'; c.textBaseline='alphabetic';
  // back
  const bx=2420; c.textAlign='left'; c.fillStyle=C.ink;
  c.fillRect(bx-24,64,1372,14);
  c.font='800 74px '+P; c.fillText('Operations',bx-24,160); c.fillRect(bx-24,190,1372,22);
  let rn=0; const lim=o.rows??9; const row=(a,b,y)=>{ if(rn++>=lim)return; c.font='700 40px '+P; c.fillText(a,bx-24,y); c.font='500 40px '+P; c.textAlign='right'; c.fillText(b,bx+1348,y); c.textAlign='left'; };
  row('Glass','Northfield Glass',268); row('Cane sugar','Castlegate Sugars',326); row('Labels','Printwell Labels',384); 
  c.fillRect(bx-24,410,1372,8);
  row('Order','2609-4127-0093',470); row('Organic certificate','Valid to Mar 2027',528); row('Supplier payment','Up to 90 days',586);
  c.fillRect(bx-24,612,1372,14);
  barcode(c,bx-24,652,760,176,C.ink); c.font='600 34px '+I; c.fillText('2 6 0 9 4 1 2 7 0 0 9 3',bx-24+130,868);
  c.font='800 58px '+P; c.fillText('Run by',bx+800,712); c.fillText('Brain',bx+800,776);
  ring(c,bx+1240,740,100); c.restore(); return r;
}
export function ring(c,x,y,r){ // Brain mark: an open ring
  const g=c.createLinearGradient(x-r,y+r,x+r,y-r*.2); g.addColorStop(0,'#5A1FE0'); g.addColorStop(.55,'#7A34FF'); g.addColorStop(1,'#14104A'); c.strokeStyle=g; c.lineWidth=r*.46; c.lineCap='round'; c.beginPath(); c.arc(x,y,r*.74,Math.PI*.62,Math.PI*.12+Math.PI*2); c.stroke(); }
/* pouch front, 1400x1990 */
export function pouchFront(c,name,W=1400,H=1990){
  const k=W/1400; c.save(); c.scale(k,k); c.fillStyle=C.lilac; c.fillRect(0,0,1400,1990);
  const r=drawName(c,name,150,430,1100,560,C.ink,{align:'center',lines:2,valign:'middle'});
  const q=[['bean',C.ink,'#4A2FB8'],['nut',C.amber,'#F29A00'],['moon',C.violet,'#5A1FE0'],['cube',C.white,'#DCD3FF'],['nut',C.violet,'#5A1FE0'],['bean',C.teal,'#14A9B8']];
  q.forEach((a,i)=>shape(c,a[0],360+(i%3)*340,1210+(i/3|0)*340,310,a[1],a[2])); c.restore(); return r;
}
/* carton front, 1350x1900 */
export function cartonFront(c,name,W=1350,H=1900){
  const k=W/1350; c.save(); c.scale(k,k); c.fillStyle=C.amber; c.fillRect(0,0,1350,1900);
  shape(c,'moon',675,1290,980,C.violet,'#5A1FE0'); shape(c,'nut',520,1230,420,C.white,'#DCD3FF'); shape(c,'cube',850,1390,330,C.teal,'#14A9B8');
  const r=drawName(c,name,120,120,1110,600,C.ink,{align:'left',lines:2,valign:'top'}); c.restore(); return r;
}
/* chocolate bar box, 800x1800: top face (0..1660, the near end is at the bottom) and the end flap (1680..1790) */
export function barFace(c,name,W=800,H=1800){
  const k=W/800; c.save(); c.scale(k,k); c.fillStyle=C.peri; c.fillRect(0,0,800,1800); c.fillStyle=C.ink; c.fillRect(0,0,800,560);
  shape(c,'bean',215,270,330,C.amber,'#F29A00'); shape(c,'nut',560,270,330,C.white,'#DCD3FF'); shape(c,'moon',400,1090,640,C.violet,'#5A1FE0'); shape(c,'nut',300,1050,330,C.white,'#DCD3FF'); shape(c,'cube',520,1190,250,C.teal,'#14A9B8');
  if(name)barName(c,name); c.restore(); }
export function barName(c,name,col=C.ink){ drawName(c,name,44,1696,712,82,col,{align:'left',lines:1,valign:'middle'}); }

/* the long label of the close up: the front of the pack, three ways to profit, the front again. px per radian is the same as on the pack */
export const DR={H:916,step:1.466,pr:4096/6.283185,A0:-1.05,A1:5*1.466+1.05};
export function drumLabel(c,name,k){ const {H,step,pr,A0}=DR,X=a=>(a-A0)*pr,T=C; c.save(); c.scale(k,k); c.fillStyle=T.teal; c.fillRect(0,0,(DR.A1-A0)*pr,H);
  const front=i=>{ c.save(); c.beginPath(); c.rect(X(i*step)-step*pr*.5-(i?0:900),0,step*pr+900+(i?900:0),H); c.clip(); c.translate(X(i*step)-1040.4,0); jarLabel(c,name); c.restore(); }; const w=step*pr; const pan=(i,bg)=>{ c.fillStyle=bg; c.fillRect(X(i*step)-w/2,0,w+1,H); return X(i*step)-w/2; };
  front(0); front(5); const wr=(t,x,y,W,lh)=>wrapText(c,t,x,y,W,lh);
  let x=pan(1,T.violet)+86; c.fillStyle='#fff'; c.textAlign='left'; c.textBaseline='alphabetic'; c.font='800 176px '+P; c.letterSpacing='-9px'; let y=226; for(const l of['Three','ways to','more','profit']){ c.fillText(l,x-8,y); y+=150; } c.letterSpacing='0px'; c.font='600 33px '+P; wr('One system. Brain cuts costs, grows revenue and protects it, all at once.',x,y-34,W0(w),44);
  x=pan(2,T.white)+70; c.fillStyle=T.violet; c.font='800 452px '+P; c.letterSpacing='-32px'; const m=c.measureText('40%').width; const f=Math.min(1,(w-150)/m); c.font=`800 ${452*f}px `+P; c.letterSpacing=-32*f+'px'; c.fillText('40%',x-14,470); c.letterSpacing='-3px'; c.fillStyle=T.ink; c.font='700 92px '+P; c.fillText('lower annual',x,628); c.fillText('COGS',x,724); c.letterSpacing='0px'; c.fillStyle=T.ink; c.fillRect(x,790,w-150,14);
  x=pan(3,T.ink)+80; c.fillStyle=T.teal; c.font='800 104px '+P; c.letterSpacing='-5px'; c.fillText('Same recipe.',x,176); c.fillText('Bigger margin.',x,284); c.letterSpacing='0px'; c.fillStyle='#fff'; c.font='500 38px '+I; wr('Lower costs at every step, without touching the recipe. Brain finds savings across your whole operation: stronger rates through the network, the right suppliers for your spec and hours of admin your team gets back.',x,392,w-160,56);
  x=pan(4,tint(c,'#9A70FF','#D6C9FF',.5,6.4))+80; y=96; for(const [a,b] of [['Group purchasing','Pooled rates on the ingredients you buy most, without changing your recipe.'],['Supplier sourcing','Qualified suppliers matched to your spec, with quotes compared on price and lead time.'],['Supply chain alerts','Price, supply and regulatory moves on your ingredients, flagged before your next order.']]){ c.fillStyle=T.ink; c.fillRect(x,y-22,w-160,12); c.font='700 58px '+P; c.letterSpacing='-1.5px'; c.fillText(a,x,y+62); c.letterSpacing='0px'; c.font='500 35px '+I; wr(b,x,y+118,w-160,48); y+=278; }
  c.restore(); }
const W0=w=>w-172;
/* round sticker on the lid, 1024 px */
export function sticker(c,name){ c.fillStyle=C.teal; c.fillRect(0,0,1024,1024); c.fillStyle=C.ink; const cols=[[C.violet,'#5A1FE0'],[C.amber,'#F29A00'],[C.white,'#DCD3FF'],[C.ink,'#2B2379']]; for(let i=0;i<18;i++){ const a=i/18*Math.PI*2; c.save(); c.translate(512+Math.sin(a)*428,512-Math.cos(a)*428); c.rotate(a); shape(c,S[i%4],0,0,104,cols[(i*3)%4][0],cols[(i*3)%4][1]); c.restore(); } drawName(c,name,212,300,600,424,C.ink,{align:'center',lines:2,valign:'middle'}); }
/* the receipt, 1200 px wide. returns the length that was used */
export function receipt(c,photo,draw=true){ const T='#120E3A',W=1200,m=76; let y=96; const t=(s,x,yy,f,al='left',ls=0)=>{ if(!draw)return; c.font=f; c.textAlign=al; c.letterSpacing=ls+'px'; c.fillText(s,x,yy); c.letterSpacing='0px'; }; const bar=(h,g=0)=>{ if(draw)c.fillRect(m,y,W-2*m,h); y+=h+g; }; const dash=()=>{ if(draw)for(let x=m;x<W-m;x+=30)c.fillRect(x,y,17,6); y+=6; };
  if(draw){ c.fillStyle='#fff'; c.fillRect(0,0,c.canvas.width,c.canvas.height); c.fillStyle=T; } y+=60; t('Agua de Madre',m,y+56,'800 104px '+P,'left',-4); y+=112; for(const l of['What changed when Agua de Madre','put Brain behind the brand.']){ y+=58; t(l,m,y,'600 46px '+P,'left',-.8); } y+=58; dash();
  for(const [n,a,b] of [['40%','lower annual','COGS'],['98%','on-time, in-full','delivery'],['12 hrs','a week back for the','team to grow the brand'],['14X','return on','investment']]){ y+=196; t(n,m-6,y,'800 188px '+P,'left',-11); t(a,W-m,y-64,'600 42px '+P,'right'); t(b,W-m,y-10,'600 42px '+P,'right'); y+=54; dash(); }
  y+=50; if(photo&&draw)c.drawImage(photo,m,y,430,430); const qx=m+478; let q=y+44; if(draw){ c.font='600 44px '+P; const words='“Opply aren’t just a supplier, they’re a trusted partner. They feel like an extension of the Agua de Madre team…”'.split(' '); let L=''; for(const k of words){ if(L&&c.measureText(L+' '+k).width>W-m-qx){ c.textAlign='left'; c.fillText(L,qx,q); L=k; q+=58; } else L=L?L+' '+k:k; } c.fillText(L,qx,q); } y+=430; y+=70; t('Leon Pullin',m,y,'700 46px '+P); t('Managing Director, Agua de Madre',W-m,y,'600 34px '+P,'right'); y+=54; dash(); y+=46; if(draw)barcode(c,m,y,W-2*m,170,T,11,110); y+=170+60; t('Run by Brain',m,y,'800 58px '+P,'left',-2); y+=150; return y; }
/* a photo the way a thermal printer does it: dots */
export function thermal(img,n=172){ const a=document.createElement('canvas'); a.width=a.height=n; const x=a.getContext('2d',{willReadFrequently:true}); const s=Math.min(img.width,img.height); x.drawImage(img,(img.width-s)/2,(img.height-s)*.2,s,s,0,0,n,n); const d=x.getImageData(0,0,n,n),p=d.data,g=new Float32Array(n*n); for(let i=0;i<n*n;i++){ const l=(p[i*4]*.3+p[i*4+1]*.59+p[i*4+2]*.11)/255; g[i]=Math.min(1,Math.max(0,(l-.10)*1.28)); } for(let y=0;y<n;y++)for(let q=0;q<n;q++){ const i=y*n+q,o=g[i],v=o>.5?1:0,e=o-v; g[i]=v; if(q+1<n)g[i+1]+=e*7/16; if(y+1<n){ if(q)g[i+n-1]+=e*3/16; g[i+n]+=e*5/16; if(q+1<n)g[i+n+1]+=e/16; } } for(let i=0;i<n*n;i++){ const v=g[i]>.5; p[i*4]=v?255:18; p[i*4+1]=v?255:14; p[i*4+2]=v?255:58; p[i*4+3]=255; } x.putImageData(d,0,0); const b=document.createElement('canvas'); b.width=b.height=n*3; const z=b.getContext('2d'); z.imageSmoothingEnabled=false; z.drawImage(a,0,0,n*3,n*3); return b; }

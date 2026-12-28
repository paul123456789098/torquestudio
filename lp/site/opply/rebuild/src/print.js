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
// flat ingredient shapes: hazelnut, cocoa bean, sugar cube, cocoa half-moon
export function shape(c,k,x,y,s,a,b){
  c.save(); c.translate(x,y); c.scale(s,s); c.fillStyle=a; c.beginPath();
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
  const cols=[[C.violet,'#5A1FE0'],[C.amber,'#F29A00'],[C.white,'#DCD3FF'],[C.ink,'#2B2379']]; const y0=716,s=300;
  for(let i=-1;i<15;i++){ const a=cols[(i+8)%4]; shape(c,S[(i*3+9)%4],150+i*296,y0,s*.88,a[0],a[1]); }
  c.fillStyle=C.teal; c.fillRect(2330,0,1540,916);
  // front
  const r=drawName(c,name,1040-660,70,1320,470,C.ink,{align:'center',lines:2,valign:'middle'});
  c.font='600 40px '+P; c.fillStyle=C.ink; c.textAlign='center'; c.textBaseline='alphabetic';
  // back
  const bx=2420; c.textAlign='left'; c.fillStyle=C.ink;
  c.fillRect(bx-24,64,1372,14);
  c.font='800 74px '+P; c.fillText('Operations',bx-24,160); c.fillRect(bx-24,190,1372,22);
  const row=(a,b,y)=>{ c.font='700 40px '+P; c.fillText(a,bx-24,y); c.font='500 40px '+P; c.textAlign='right'; c.fillText(b,bx+1348,y); c.textAlign='left'; };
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

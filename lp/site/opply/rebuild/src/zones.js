import {drawName,shape,ring,C} from './print.js';
import {brand} from './jar.js';
/* what the jar prints on the table. Every panel is 540 units high */
export const ZH=540, ZONES=[{k:'name',w:900},{k:'agents',w:1090},{k:'intel',w:1090},{k:'net',w:1090},{k:'fin',w:1090}];
const P='Poppins, sans-serif';
const T=(c,s,x,y,size,w,col,al='left')=>{ c.font=`${w} ${size}px ${P}`; c.fillStyle=col; c.textAlign=al; c.textBaseline='alphabetic'; c.fillText(s,x,y); return c.measureText(s).width; };
const W=(c,s,x,y,size,w,col,mw,lh)=>{ c.font=`${w} ${size}px ${P}`; c.fillStyle=col; c.textAlign='left'; let L=''; for(const k of s.split(' ')){ const t=L?L+' '+k:k; if(c.measureText(t).width>mw&&L){ c.fillText(L,x,y); y+=lh; L=k; } else L=t; } c.fillText(L,x,y); return y+lh; };
const side=(c,h,t,p,col)=>{ T(c,h,52,120,92,700,col); let y=W(c,t,54,186,34,600,col,390,41); W(c,p,54,Math.max(y+14,290),24,500,col,392,34); };
const round=(c,x,y,w,h,r)=>{ c.beginPath(); c.roundRect(x,y,w,h,r); };
export const ST=[[574,132],[794,132],[1014,132],[1014,384],[794,384],[574,384]], STN=['Requested','Sourced','Approved','Ordered','Delivering','Paid'];
export const COLS=[3,3,4,4,5,6], CU={x:610,y:470,p:74,s:57};
export const SLOT=[[610,398],[794,398],[978,398]];
const D={
 name(c,w){ c.fillStyle=C.teal; c.fillRect(0,0,w,ZH); const q=[['nut',C.violet,'#5A1FE0'],['bean',C.amber,'#F29A00'],['cube',C.white,'#DCD3FF'],['moon',C.ink,'#2B2379'],['nut',C.amber,'#F29A00']]; q.forEach((a,i)=>shape(c,a[0],110+i*170,432,148,a[1],a[2])); drawName(c,brand.name,52,34,w-104,300,C.ink,{align:'left',lines:2,valign:'middle'}); },
 agents(c,w){ c.fillStyle=C.violet; c.fillRect(0,0,w,ZH); side(c,'Agents','The work behind the brand, run end to end.','From the first quote to the final invoice, Brain’s agents run it end to end with full visibility on the work it’s doing for you.','#fff');
  c.strokeStyle=C.teal; c.lineWidth=54; c.lineJoin='round'; c.lineCap='round'; c.beginPath(); c.moveTo(ST[0][0],ST[0][1]); c.lineTo(ST[2][0],ST[2][1]); c.lineTo(ST[3][0],ST[3][1]); c.lineTo(ST[5][0],ST[5][1]); c.stroke();
  ST.forEach(([x,y],i)=>{ c.fillStyle='#fff'; c.beginPath(); c.arc(x,y,44,0,7); c.fill(); T(c,STN[i],x,y+(i==2?-70:88),26,600,'#fff','center'); }); },
 intel(c,w){ c.fillStyle='#EDE6FF'; c.fillRect(0,0,w,ZH); side(c,'Intelligence','Insight, then a recommendation, then action.','Brain watches prices, supply and regulation for the materials you buy, tells you what to do about it, and acts once you say yes.',C.ink);
  T(c,'Cane sugar',1040,58,28,600,C.ink,'right'); T(c,'+8.4%',1040,128,68,700,C.violet,'right');
  const y=CU.y+CU.s/2-3*CU.s-14; c.fillStyle=C.violet; c.fillRect(CU.x-42,y-12,1048-CU.x+42-8,12); T(c,'Fix your sugar',CU.x-42,y-72,32,700,C.ink); T(c,'price to April',CU.x-42,y-34,32,700,C.ink); },
 net(c,w){ c.fillStyle=C.peri; c.fillRect(0,0,w,ZH); side(c,'Network','Thousands of brands and suppliers, connected.','Supplier reach that would take years to build, ready on day one. Thousands of qualified suppliers, matched to your spec by Brain.',C.ink);
  SLOT.forEach(([x,y],i)=>{ c.fillStyle=C.violet; c.beginPath(); c.arc(x,y,62,0,7); c.fill(); T(c,['Location','Certification','Lead time'][i],x,y+104,26,600,C.ink,'center'); }); },
 fin(c,w){ c.fillStyle=C.teal; c.fillRect(0,0,w,ZH); side(c,'Finance','Suppliers paid on their terms. You pay later.','Keep your cash for growth. Opply pays your suppliers on their terms, and you pay us in up to 90 days, every invoice matched to its order.',C.ink);
  c.fillStyle=C.ink; [30,186,342,498].forEach((y,i)=>c.fillRect(500,y,540,i%3?8:14)); const r=[['Castlegate Sugars','On credit','$9,240'],['Northfield Glass','Supplier paid','$9,120'],['Printwell Labels','Due this week','$1,860']]; r.forEach((a,i)=>{ const y=30+156*i; T(c,a[0],618,y+80,26,700,C.ink); T(c,a[1],618,y+115,24,500,C.ink); T(c,a[2],1040,y+101,45,700,C.ink,'right'); }); }
};
export const drawZone=(c,i)=>D[ZONES[i].k](c,ZONES[i].w);

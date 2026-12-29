// text painted on the building: one strip of a texture array per line of the script, thrown on the wall by the projector
import P from './paths.json'; import {cl,ss,HRS,T} from './story.js'; import * as W from './words.js';
const LIT=[4.6,4.5,4.3], INK=[.030,.025,.021], WHITE=[3.3,3.2,3.0], CREAM=[1.02,.90,.72];
export function paints(E){ const L={}; let n=0; const put=(k,lines,o)=>{ const l=n++; L[k]={l,...E.brush(l,lines,o)}; }; const wrap=(t,m)=>{ const o=['']; for(const w of t.split(' ')){ if((o.at(-1)+' '+w).trim().length>m) o.push(w); else o.at(-1)?o[o.length-1]+=' '+w:o[o.length-1]=w; } return o; };
  put('say',[W.SAY],{px:122}); E.paintDone();
  const rest=[]; { const put=(k,l,o)=>rest.push([k,l,o]);
  W.STEPS.forEach((s,i)=>{ put('b'+i,[s[1]],{px:104}); const w=wrap(s[2],Math.ceil(s[2].length/3)+5); put('t'+i,w,{px:Math.min(74,220/w.length/1.16),wg:500}); });
  HRS.forEach((h,i)=>{ put('d'+i,[W.DAY[h]],{px:118}); });
  W.WORK.forEach((w,i)=>{ put('w'+i,[w[0]],{px:130}); put('f'+i,[w[1]],{px:74,wg:500}); }); }
  const more=async wait=>{ for(let i=0;i<rest.length;i++){ put(...rest[i]); if(i%4===3) await wait(); } E.paintDone(); };
  const po=new Float32Array(40),pu=new Float32Array(40),pv=new Float32Array(40),pc=new Float32Array(40); let c=0;
  const flat=(k,x,y,z,em,col,a,al=.5,set=0)=>{ const q=L[k]; if(!q||a<=.002||c>=10) return; const w=2048*em/q.px,h=256*em/q.px,t=q.w*em/q.px; po.set([x-t*al-q.x0*em/q.px,y,z-h/2,q.l],c*4); pu.set([w,0,0,0],c*4); pv.set([0,0,h,set],c*4); pc.set([...col,a],c*4); c++; };
  const drum=(k,ang,z,em,shift,col,a)=>{ const q=L[k]; if(!q||a<=.002||c>=10) return; const w=2048*em/q.px,h=256*em/q.px; po.set([ang+(shift+w/2-q.x0*em/q.px)/9,0,z-h/2+.099*(shift+w/2),q.l],c*4); pu.set([w,0,0,9],c*4); pv.set([.099,0,h,0],c*4); pc.set([...col,a],c*4); c++; };
  const draw=(s,st,M)=>{ c=0;
    if(st.set==='hall'&&!st.typed) flat('say',0,-28.6,2.645,.132,CREAM,1,.5,1);
    if(st.set==='well') for(let k=0;k<6;k++){ const y=.24-.13*k,z=4.57+4.872*k,d=Math.abs(st.wt-(.33+.105*k)); if(d>.115) continue; const a=1,up=k===1?.50:0; drum('b'+k,y*2*Math.PI,z+3.72+up,.74,-4.6,LIT,a); drum('t'+k,y*2*Math.PI,z+2.42+up,.44,-4.6,LIT,a); }
    if(st.set==='court'&&st.u!=null){ const i=Math.round(st.g); for(let j=Math.max(0,i-1);j<=Math.min(23,i+1);j++){ if(j===16) continue; const [x,z]=P.bay.c[j],h=HRS[j],dark=[20,21,23,1,4].includes(h); flat('d'+j,x,0,z-.262,.31,dark?CREAM:INK,.96,.5,1); }
      if(st.lamp){ const [x,z]=P.bay.c[16],o=(M.turn+P.lan[3]*Math.PI/180)/(Math.PI/3); const intro=M.held?0:M.intro,nm=M.held?1:M.names; flat('d16',x,0,z-.262,.31,CREAM,intro*Math.min(1,M.lamp/14),.5,1); for(let k=0;k<6;k++){ let d=(o-k)%6; d=d>3?d-6:d<-3?d+6:d; const a=(1-ss(.20,.46,Math.abs(d)))*Math.min(1,M.lamp/14)*nm; flat('w'+k,x,0,z-.150,.255,CREAM,a,.5,1); flat('f'+k,x,0,z-.372,.190,CREAM,a*.94,.5,1); } } }
    if(c){ st.po=po; st.pu=pu; st.pv=pv; st.pc=pc; st.pn=c; } }; draw.more=more; return draw; }

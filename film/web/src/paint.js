// text painted on the building: one strip of a texture array per line of the script, thrown on the wall by the projector
import P from './paths.json'; import {cl,ss,HRS} from './story.js'; import * as W from './words.js';
const LIT=[4.6,4.55,4.45], INK=[.030,.027,.025], TAR=[.085,.080,.075], CREAM=[2.2,2.1,1.95], SHINE=[2.6,2.55,2.45];
export function paints(E){ const slim=innerWidth<900, L={}; let n=0; const put=(k,lines,o)=>{ const l=n++; L[k]={l,...E.brush(l,lines,o)}; }; const wrap=(t,m)=>{ const o=['']; for(const w of t.split(' ')){ if((o.at(-1)+' '+w).trim().length>m) o.push(w); else o.at(-1)?o[o.length-1]+=' '+w:o[o.length-1]=w; } return o; };
  put('say',[W.SAY],{px:122}); E.paintDone();
  const rest=[]; { const put=(k,l,o)=>rest.push([k,l,o]);
  W.WHAT.forEach((t,i)=>put('o'+i,[t],{px:150}));
  W.STEPS.forEach((s,i)=>{ put('b'+i,[s[1]],{px:104}); const w=wrap(s[2],Math.ceil(s[2].length/3)+5); put('t'+i,w,{px:Math.min(74,220/w.length/1.16),wg:500}); });
  HRS.forEach((h,i)=>{ put('d'+i,[W.DAY[h]],{px:118}); });
  W.WORK.forEach((w,i)=>{ put('w'+i,[w[0]],{px:130}); put('f'+i,slim?wrap(w[1],46):[w[1]],{px:74,wg:500}); }); }
  const more=async job=>{ for(const q of rest) await job(()=>put(...q)); await job(()=>E.paintDone()); };
  const buf=()=>({po:new Float32Array(40),pu:new Float32Array(40),pv:new Float32Array(40),pc:new Float32Array(40)}), A=buf(), B=buf(); let b=A,c=0;
  const flat=(k,x,y,z,em,col,a,al=.5,set=0)=>{ const q=L[k]; if(!q||a<=.002||c>=10) return; const w=2048*em/q.px,h=256*em/q.px,t=q.w*em/q.px; b.po.set([x-t*al-q.x0*em/q.px,y,z-h/2,q.l],c*4); b.pu.set([w,0,0,0],c*4); b.pv.set([0,0,h,set],c*4); b.pc.set([...col,a],c*4); c++; };
  const drum=(k,ang,z,em,shift,col,a,rise=.099)=>{ const q=L[k]; if(!q||a<=.002||c>=10) return; const w=2048*em/q.px,h=256*em/q.px; b.po.set([ang+(shift+w/2-q.x0*em/q.px)/9,0,z-h/2+rise*(shift+w/2),q.l],c*4); b.pu.set([w,0,0,9],c*4); b.pv.set([rise,0,h,0],c*4); b.pc.set([...col,a],c*4); c++; };
  const lay=(st,s,M)=>{ c=0;
    if(st.set==='hall'&&!st.typed) flat('say',-12.95,0,1.13,1.30,SHINE,1,0,1);
    if(st.set==='well'){ if(st.wt<.20) for(let i=0;i<4;i++) drum('o'+i,0,7.30-i*.76,.74,-5.8,TAR,1,0); for(let k=0;k<6;k++){ const y=.24-.13*k,z=4.57+4.872*k,d=Math.abs(st.wt-(.33+.105*k)); if(d>.115||st.wt<.215) continue; const up=k===1?.50:0; drum('b'+k,y*2*Math.PI,z+3.72+up,.80,-4.8,TAR,1); drum('t'+k,y*2*Math.PI,z+2.36+up,.475,-4.8,TAR,1); } }
    if(st.set==='court'&&st.u!=null){ const i=Math.round(st.g); for(let j=Math.max(0,i-1);j<=Math.min(23,i+1);j++){ if(j===16) continue; const [x,z]=P.bay.c[j],h=HRS[j],dark=h===4; flat('d'+j,x,0,z-.27,.40,dark?CREAM:INK,1,.5,1); }
      if(st.lamp){ const [x,z]=P.bay.c[16],o=(M.turn+P.lan[3]*Math.PI/180)/(Math.PI/3); const intro=M.held?0:M.intro,nm=M.held?1:M.names; flat('d16',x,0,z-.27,.40,CREAM,intro*Math.min(1,M.lamp/14),.5,1); for(let k=0;k<6;k++){ let d=(o-k)%6; d=d>3?d-6:d<-3?d+6:d; const a=(1-ss(.20,.46,Math.abs(d)))*Math.min(1,M.lamp/14)*nm; flat('w'+k,x,0,z-(slim?.125:.165),slim?.26:.34,CREAM,a,.5,1); flat('f'+k,x,0,z-.425,slim?.15:.215,CREAM,a*.94,.5,1); } } }
    if(c) Object.assign(st,{po:b.po,pu:b.pu,pv:b.pv,pc:b.pc,pn:c}); };
  const draw=(s,st,M)=>{ b=A; lay(st,s,M); if(st.next){ b=B; lay(st.next,s,M); } }; draw.more=more; return draw; }

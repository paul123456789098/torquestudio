// places, cameras and light states of the page
import {lerp,clamp,smooth} from './gl.js';
export const RAD=Math.PI/180, HT=Math.tan(21*RAD), ASP=1512/827, L=[0,0,1.83];
const orb=(yaw,fx,o={})=>({yaw,fx,R:2.65,z:1.92,pitch:3.4,hy:HT,...o});
export const posOf=s=>{ if(s.p) return s.p; const a=s.yaw*RAD+Math.atan(s.fx*HT*ASP); return [-s.R*Math.sin(a),-s.R*Math.cos(a),s.z] };
// one row per resting place of the page; k is the plate it stands on
const A=orb(-12,.53,{pitch:4.0});
export const ST=[
 {id:'home',k:'A',v:A},
 {id:'demo',k:'A',v:A},
 {id:'cherry',k:'B',v:orb(38,-.56,{pitch:5.0})},
 {id:'gold',k:'C',v:orb(100,.54,{pitch:4.5})},
 {id:'raccoon',k:'D',v:orb(150,-.56,{R:3.1,pitch:8.0})},
 {id:'studio',k:'E',v:orb(195,.32,{R:2.9,pitch:3.0})},
 {id:'studio2',k:'E',v:orb(195,.32,{R:2.9,pitch:3.0})},
 {id:'promise',k:'F',v:{p:[-1.18,1.31,1.92],yaw:206.7,pitch:2.7,hy:.29}},
 {id:'turn',k:'J',v:{p:[-1.9,1.5,3.2],yaw:241,pitch:6.0,hy:HT}},
 {id:'faq',k:'G',v:{p:[-5.1,2.2,6.02],yaw:270,pitch:0,hy:HT}},
 {id:'faq2',k:'H',v:{p:[-5.1,2.2,2.15],yaw:270,pitch:0,hy:HT}},
 {id:'mid',k:'I',v:{p:[-2.77,-.2,1.92],yaw:309,pitch:3.8,hy:HT}},
 {id:'contact',k:'A',v:{...A,yaw:348}},
];
export const N=ST.length;
// outer edge of the lantern or the kiosk at every resting place, in lens units: narrow windows slide the lens so that it stays whole
export const EDGE=[.70,.70,-.72,.735,-.62,.53,.53,.478,0,0,0,0,.70];
// where the light goes: middle of the picture, direction of the wall, width
export const AIM=[
 [-6.47,8.2,3.79,0,1,7.0],[-7.02,8.2,3.89,0,1,5.9],[3.62+.763*4.35,8.26-.647*4.35,3.9,.647,.763,5.5],[9.17,2.21,3.9,.9722,.2343,5.5],[2.78,-12.04,5.92,.222,-.975,5.6],
 [2.78,-12.04,5.92,.222,-.975,5.6],[2.78,-12.04,5.92,.222,-.975,5.6],[-3,-14,6,-.2,-.98,7],[-9,-8,5,-.7,-.7,7],[-8.62,8.2,3.02,0,1,4.6],[-8.62,8.2,3.02,0,1,4.6],[-8.62,8.2,3.02,0,1,4.6],[-6.47,8.2,3.79,0,1,7.0]];
// the wall the light really lands on, where it is not the plane it is aimed at
export const WALL={3:[[3.62,8.26,.647,.763],[9.0,3.7,.9933,.1157]]};
// ambient, street lamps, thrown picture, leak of the lantern, exposure
export const LIGHT=[
 [.82,1.30,1.05,.085,4.6],[.82,1.25,1.05,.075,4.6],[.82,1.25,1.05,.06,4.6],[.82,.95,1.1,.07,4.6],[.90,1.05,1.65,.07,4.6],
 [.80,.95,.0,.26,4.4],[.80,.95,.0,.26,4.4],[.8,.95,.0,.12,4.4],[.95,.90,.0,.16,4.5],[1.1,1.0,.0,.20,4.6],[1.1,1.0,.0,.20,4.6],[.95,1.1,1.0,.16,4.5],[.84,1.25,1.02,.09,4.6]];
// places where street lamps step back so that words and pictures read: x, y, radius, how much
export const ZONE=[[-7,8,5,.36],[-7,8,5,.36],[9,3.6,5.5,.62],[9.3,1.6,6,.62],[3,-10,7.5,.86],[3.2,-8.6,9.5,.93],[3.2,-8.6,9.5,.93],[-9.5,-26,15,.72],[-9,-9,6,.2],[-11,2,6,0],[-11,2,6,0],[-9,6,6,.1],[-7,8,5.4,.64]];
export const mixRow=(T,i,t)=>T[i].map((x,k)=>lerp(x,T[Math.min(i+1,T.length-1)][k],t));
const ang=(a,b,t)=>a+(b-a)*t;
// the house with the questions waits a moment while its headline turns away
export const tune={h9:.14};
export function pose(s){ s=clamp(s,0,N-1); const i=Math.min(Math.floor(s),N-2); let u=s-i; if(ST[i].id==='faq') u=clamp((u-tune.h9)/(1-tune.h9)); const a=ST[i].v, b=ST[i+1].v; const yb=b.yaw, yaw=ang(a.yaw,yb,ST[i].id==='turn'?1-Math.pow(1-u,1.7):u); let p; if(!a.p&&!b.p) p=posOf({yaw,fx:lerp(a.fx,b.fx,u),R:lerp(a.R,b.R,u),z:lerp(a.z,b.z,u)}); else { const q0=posOf(a),q1=posOf(b); p=q0.map((x,k)=>lerp(x,q1[k],u)) } let w=u; if(ST[i].k==='F'){ w=u*u*u; p[2]=lerp(posOf(a)[2],posOf(b)[2],w) } return {p,yaw,pitch:lerp(a.pitch,b.pitch,w),hy:lerp(a.hy,b.hy,w)} }
export function basis(v){ const y=v.yaw*RAD,p=v.pitch*RAD,cp=Math.cos(p); const f=[Math.sin(y)*cp,Math.cos(y)*cp,Math.sin(p)], r=[Math.cos(y),-Math.sin(y),0]; const u=[r[1]*f[2]-r[2]*f[1],r[2]*f[0]-r[0]*f[2],r[0]*f[1]-r[1]*f[0]]; return {f,r,u,p:v.p} }
export function viewProj(b,hx,hy,shx=0,shy=0){ const {r,u,f,p}=b; const d=(a)=>-(a[0]*p[0]+a[1]*p[1]+a[2]*p[2]); const n=.06; // infinite far plane
 // clip = P*V, column major
 const X=[r[0]/hx+shx*f[0],r[1]/hx+shx*f[1],r[2]/hx+shx*f[2],d(r)/hx+shx*d(f)], Y=[u[0]/hy+shy*f[0],u[1]/hy+shy*f[1],u[2]/hy+shy*f[2],d(u)/hy+shy*d(f)], W=[f[0],f[1],f[2],d(f)], Z=[W[0],W[1],W[2],W[3]-2*n];
 return new Float32Array([X[0],Y[0],Z[0],W[0],X[1],Y[1],Z[1],W[1],X[2],Y[2],Z[2],W[2],X[3],Y[3],Z[3],W[3]]) }
export const GAMES=[['velvet-sevens','Velvet Sevens'],['cherry-fuse','Cherry Fuse'],['gold-alley','Gold Alley'],['rooftop-raccoon','Rooftop Raccoon'],['disco-dynasty','Disco Dynasty'],['lantern-rush','Lantern Rush'],['night-diner','Night Diner'],['alley-magic','Alley Magic']];
// what lies in the gate at every resting place: 8 headline, 9 last headline, 10 nothing
// how far the shutter under the picture is open: a headline leaves room for the words below it
export const GATE=[.80,1,1,1,1,1,1,1,1,1,0,1,.74];
// further plates that close what the two neighbours do not see; L is the turn without the kiosk
export const EXTRA={2:'M',6:'J',7:'L',8:'LH',9:'K',10:'J'};
export const SHOW=[8,0,1,2,3,3,3,10,10,10,10,5,9];
// the page pushes the strips up, the lever throws them down
export const CELL=[0,-4,-8,-12,-16,-18,-18,-20,-22,-24,-24,-26,-30];

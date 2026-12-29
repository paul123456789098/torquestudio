// numbers of the set shared by the page and the lab
import {gl,tex} from './gl.js';
export const LC=[-18.9,-12.6,.62], LAMP=[-18.9,-12.6,2.05], LEAK=[.02,.0124,.006];
export const GAMES=['velvet-sevens','cherry-fuse','gold-alley','rooftop-raccoon'];
const R=Math.PI/180;
export const cam=m=>({R:new Float32Array([m.m[0][0],m.m[1][0],m.m[2][0],m.m[0][1],m.m[1][1],m.m[2][1],m.m[0][2],m.m[1][2],m.m[2][2]]),p:m.p,k:[36/m.mm,m.sx,m.sy]});
export const cu=(n,c)=>({[n+'.R']:c.R,[n+'.p']:c.p,[n+'.k']:c.k});
export function beam(yaw,pit){ const a=yaw*R,b=pit*R,d=[Math.cos(a)*Math.cos(b),Math.sin(a)*Math.cos(b),Math.sin(b)],r=[Math.sin(a),-Math.cos(a),0],u=[r[1]*d[2]-r[2]*d[1],r[2]*d[0]-r[0]*d[2],r[0]*d[1]-r[1]*d[0]]; return [...r,...u,...d] }
export function beams(L){ const m=new Float32Array(36),h=new Float32Array(16); L.forEach((b,i)=>{ m.set(beam(b.yaw,b.pit),i*9); h.set([b.hw,b.k,b.th||0,0],i*4) }); return {uBeams:L.length,uBm:m,uBh:h} }
export async function artTex(load){ const t=gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D_ARRAY,t); gl.texStorage3D(gl.TEXTURE_2D_ARRAY,9,gl.SRGB8_ALPHA8,1536,1024,4); const im=await Promise.all(GAMES.map(load)); gl.bindTexture(gl.TEXTURE_2D_ARRAY,t); im.forEach((b,i)=>gl.texSubImage3D(gl.TEXTURE_2D_ARRAY,0,0,0,i,1536,1024,1,gl.RGBA,gl.UNSIGNED_BYTE,b)); gl.generateMipmap(gl.TEXTURE_2D_ARRAY); const p=(a,b)=>gl.texParameteri(gl.TEXTURE_2D_ARRAY,a,b); p(gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR); p(gl.TEXTURE_MAG_FILTER,gl.LINEAR); p(gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE); p(gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE); const e=gl.getExtension('EXT_texture_filter_anisotropic'); if(e) gl.texParameterf(gl.TEXTURE_2D_ARRAY,e.TEXTURE_MAX_ANISOTROPY_EXT,8); return t }
export const NONE={uArm:[0,0,0,0],uArmF:[0,1,1,5],uArmP:[0,0],uArmM:new Float32Array([1,0,0,1,1,0,0,1]),uAir:[0,0],uWa:[-1,0,0,0],uWb:[0,0,0,0],uWave:[0,0,0],uSignA:[0,0,0,1],uSignB:[1,0,0,1],uSpunS:[1,0],uSkin:0,uSw:[0,0,0],uRevR:[0,0,0,0],uTk:new Float32Array(18),uLeak:LEAK,uLamp:LAMP,uLC:LC};

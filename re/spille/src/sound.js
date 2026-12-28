import {bytes} from './assets.js';
// ready recordings only; they sound after a press, never by themselves
let ac=null; const B={}; export const snd={on:true};
async function get(n){ if(!ac) ac=new (window.AudioContext||window.webkitAudioContext)(); if(ac.state==='suspended') ac.resume(); if(!B[n]) B[n]=bytes('snd/'+n+'.mp3').then(b=>ac.decodeAudioData(b.slice().buffer)); return B[n] }
export async function play(n,{v=1,r=1,at=0}={}){ if(!snd.on) return {stop(){}}; try{ const b=await get(n); const s=ac.createBufferSource(),g=ac.createGain(); s.buffer=b;s.playbackRate.value=r;g.gain.value=v; s.connect(g).connect(ac.destination); s.start(ac.currentTime+at); return {stop(t=.12){ try{ g.gain.setTargetAtTime(0,ac.currentTime,t/3); s.stop(ac.currentTime+t) }catch(e){} }} }catch(e){ return {stop(){}} } }

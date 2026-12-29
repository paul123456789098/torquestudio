// the package leaflet: folded paper that opens sideways over the studio, every fold is a working document
import {env} from './section.js';import {clamp,ss,lin,lerp,io} from './engine/math.js';
const W=[.67,.88,.66,.80,.72,1.02];
export class Leaflet{
  constructor(el,app){this.el=el;this.app=app;this.p=[...el.querySelectorAll('.pan')];this.sh=this.p.map(()=>-1);this.ready=true;this.on=null}
  layout(Y){const r=document.getElementById('run').getBoundingClientRect();this.top=r.top+Y;this.H=r.height;const s=Math.max(1,900/env.vw);this.w=W.map((w,i)=>Math.round(i===5?env.vw*1.02:env.small?env.vw*.94:w*env.vw*s));this.p.forEach((e,i)=>{e.style.width=this.w[i]+1+'px'});this.sum=this.w.reduce((a,b)=>a+b,0);this.k='';
    // where each document sits in the middle of the window, for the links from the first screen
    let x=0;const ids=['','p5','p3','p2','p1'];this.w.forEach((w,i)=>{if(ids[i]){const c=x+w/2-env.vw*.5;const t=this.inv(c);const a=document.getElementById(ids[i]);a.style.top=Math.round(t*this.H-env.vh)+'px'}x+=w})}
  // p: 0 leaflet waits outside on the right, 1 the last fold covers the window
  x(p){return lerp(env.vw*1.04,-(this.sum-env.vw),p)}
  inv(c){return clamp((env.vw*1.04+c)/(env.vw*1.04+this.sum-env.vw))}
  frame(now,dt,Y){const p=clamp((Y-(this.top-env.vh*.95))/(this.H-env.vh*.05)),on=p>0&&p<=1&&Y<this.top+this.H+env.vh;const k=p.toFixed(5);if(k===this.k)return false;this.k=k;if(on!==this.on){this.on=on;this.el.classList.toggle('on',on)}if(!on){this.app.cover=1;return false}
    const X=this.x(p),vw=env.vw;let x=X,flat=X<=0;for(let i=0;i<this.p.length;i+=2){const w0=this.w[i],w1=this.w[i+1];
      // a pair of folds opens while it comes in from the right
      const c=(x+w0*.35)/vw,a=(1-io(clamp(1.22-c)))*1.16*(i===4?ss(1.0,.72,p*.0+c>0?1-c:1):1);const co=Math.cos(a),si=Math.sin(a);if(x<vw&&Math.abs(a)>.0005)flat=false;
      this.set(i,x,0,a);this.set(i+1,x+w0*co,-w0*si,-Math.asin(clamp(w0*si/w1,-1,1)));x+=w0*co+w1*Math.cos(Math.asin(clamp(w0*si/w1,-1,1)))}
    // 0: flat paper hides the whole studio, .5: the studio is seen past the folds
    this.app.cover=flat&&x>vw-2?0:.5;return false}
  set(i,x,z,a){const e=this.p[i];e.style.transform=`translate3d(${x.toFixed(2)}px,0,${z.toFixed(2)}px) rotateY(${a.toFixed(4)}rad)`;const s=Math.abs(a)<.001?0:(a>0?.20*Math.sin(Math.abs(a)):.06*Math.sin(Math.abs(a)));if(Math.abs(s-this.sh[i])>.002){this.sh[i]=s;e.style.setProperty('--sh',s.toFixed(3))}}
}

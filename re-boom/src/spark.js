// The burning end of the cord: its own small canvas, so that it stays alive while the big picture rests
const VS=`#version 300 es
in vec2 q;in vec4 a;in vec4 b;uniform vec2 R;out vec2 p;out vec4 c;out float k;
void main(){vec2 d=b.xy;float l=max(length(d),.0001);d/=l;vec2 n=vec2(-d.y,d.x);vec2 s=q.x*d*(l*.5+a.z)+q.y*n*a.z;vec2 w=a.xy+s;p=vec2(q.x*(l*.5+a.z)/a.z,q.y);k=l*.5/a.z;c=vec4(b.z,b.w,a.w,0.);gl_Position=vec4(w/R*2.-1.,0.,1.);gl_Position.y*=-1.;}`;
const FS=`#version 300 es
precision highp float;in vec2 p;in vec4 c;in float k;out vec4 o;
void main(){float t=clamp(p.x,-k,k);float d=length(p-vec2(t,0.));float tail=k>.01?smoothstep(-k-1.,k,p.x):1.;float g=c.y>1.5?exp(-d*d*3.2):smoothstep(1.,.15,d);
  vec3 col=mix(vec3(1.,.16,.02),mix(vec3(1.,.52,.14),vec3(1.,.93,.78),smoothstep(.55,1.,c.x)),smoothstep(0.,.6,c.x));float a=g*tail*c.z;o=vec4(col*a,a*(c.y>1.5?.0:.0));}`;
export function createSpark(size=620){
  const cv=document.createElement('canvas');cv.className='spark';cv.style.cssText=`position:fixed;left:0;top:0;width:${size}px;height:${size}px;pointer-events:none;z-index:3;will-change:transform`;document.body.appendChild(cv);
  const g=cv.getContext('webgl2',{alpha:true,premultipliedAlpha:true,antialias:false,depth:false});if(!g)return{set(){},step(){return false;},burst(){}};
  let dpr=1;const fit=()=>{dpr=Math.min(devicePixelRatio||1,2);cv.width=cv.height=Math.round(size*dpr);g.viewport(0,0,cv.width,cv.height);};fit();addEventListener('resize',fit);
  const sh=(t,s)=>{const o=g.createShader(t);g.shaderSource(o,s);g.compileShader(o);return o;};const pr=g.createProgram();g.attachShader(pr,sh(g.VERTEX_SHADER,VS));g.attachShader(pr,sh(g.FRAGMENT_SHADER,FS));g.linkProgram(pr);g.useProgram(pr);
  const NM=320,data=new Float32Array(NM*8),q=g.createBuffer(),ib=g.createBuffer(),va=g.createVertexArray();g.bindVertexArray(va);g.bindBuffer(g.ARRAY_BUFFER,q);g.bufferData(g.ARRAY_BUFFER,new Float32Array([-1,-1,1,-1,-1,1,1,1]),g.STATIC_DRAW);const lq=g.getAttribLocation(pr,'q');g.enableVertexAttribArray(lq);g.vertexAttribPointer(lq,2,g.FLOAT,false,0,0);
  g.bindBuffer(g.ARRAY_BUFFER,ib);g.bufferData(g.ARRAY_BUFFER,data.byteLength,g.DYNAMIC_DRAW);for(const[n,o]of[['a',0],['b',16]]){const l=g.getAttribLocation(pr,n);g.enableVertexAttribArray(l);g.vertexAttribPointer(l,4,g.FLOAT,false,32,o);g.vertexAttribDivisor(l,1);}
  const uR=g.getUniformLocation(pr,'R');g.enable(g.BLEND);g.blendFunc(g.ONE,g.ONE);
  const P=[];let X=-999,Y=-999,ox=0,oy=0,on=0,want=0,ang=0,acc=0,clear=true,flick=1,ft=0;
  return{el:cv,get flicker(){return flick;},
    set(x,y,k,a=0){if(X>-900&&want>0){const dx=x-X,dy=y-Y;for(const p of P){p.x-=dx;p.y-=dy;}}X=x;Y=y;want=k;ang=a;},
    burst(n=60){for(let i=0;i<n;i++)add(1.8);},
    step(dt){on+=(want-on)*Math.min(1,dt*14);if(on<.01&&!P.length){if(!clear){g.clearColor(0,0,0,0);g.clear(g.COLOR_BUFFER_BIT);clear=true;}return false;}
      clear=false;cv.style.transform=`translate3d(${(X-size/2).toFixed(2)}px,${(Y-size/2).toFixed(2)}px,0)`;ft+=dt;flick=.82+.18*Math.sin(ft*37)+.12*Math.sin(ft*61+1)+.1*Math.random();
      acc+=dt*190*on;while(acc>1){acc--;add(1);}
      let n=0;const c=size/2,put=(x,y,r,al,dx,dy,h,soft)=>{if(n>=NM)return;const o=n*8;data[o]=x*dpr;data[o+1]=y*dpr;data[o+2]=r*dpr;data[o+3]=al;data[o+4]=dx*dpr;data[o+5]=dy*dpr;data[o+6]=h;data[o+7]=soft;n++;};
      put(c,c,150,.055*on*flick,0,0,.12,2);put(c,c,62,.16*on*flick,0,0,.3,2);put(c,c,22,.65*on*flick,0,0,.72,2);put(c+Math.random()*2-1,c+Math.random()*2-1,8.5,1.2*on*flick,0,0,1,2);
      for(let i=0;i<5;i++){const a=Math.random()*6.283,l=(7+Math.random()*30*flick);put(c+Math.cos(a)*l*.5,c+Math.sin(a)*l*.5,1.05,.85*on,Math.cos(a)*l,Math.sin(a)*l,.95,0);}
      for(let i=P.length-1;i>=0;i--){const p=P[i];p.t+=dt;if(p.t>p.l){P.splice(i,1);continue;}const dr=Math.exp(-dt*p.d);p.vx*=dr;p.vy=p.vy*dr+620*dt;p.x+=p.vx*dt;p.y+=p.vy*dt;const k=1-p.t/p.l;
        if(p.fork&&p.t>p.l*.55){p.fork=false;for(let q=0;q<3;q++){const a=Math.random()*6.283;P.push({x:p.x,y:p.y,vx:p.vx*.3+Math.cos(a)*120,vy:p.vy*.3+Math.sin(a)*120,t:0,l:.16+Math.random()*.16,d:5,r:.7,fork:false});}}
        put(c+p.x,c+p.y,p.r,Math.min(1,k*1.8),p.vx*.018,p.vy*.018,.25+.75*k,0);}
      g.bindFramebuffer(g.FRAMEBUFFER,null);g.clearColor(0,0,0,0);g.clear(g.COLOR_BUFFER_BIT);g.useProgram(pr);g.uniform2f(uR,cv.width,cv.height);g.bindBuffer(g.ARRAY_BUFFER,ib);g.bufferSubData(g.ARRAY_BUFFER,0,data.subarray(0,n*8));g.drawArraysInstanced(g.TRIANGLE_STRIP,0,4,n);return true;}};
  function add(k){if(P.length>230)return;const a=ang+(Math.random()+Math.random()+Math.random()-1.5)*2.4,v=(120+Math.pow(Math.random(),2.2)*560)*k;P.push({x:0,y:0,vx:Math.cos(a)*v,vy:Math.sin(a)*v,t:0,l:.14+Math.random()*.42,d:3.2,r:.65+Math.random()*.6,fork:Math.random()<.10});}
}

#!/usr/bin/env python3
"""Speed patches for Lamplight, /lamplight/ (run once on a clean main, from anywhere in the repo).

Nothing here changes what is drawn. A visitor with a graphics card gets a full three.js street (the flat version without 3D is
only for machines without one, and that is what a lab without a graphics card measures). What was wasted, and what is done:

AT REST
  R1 the street was drawn on every display frame although at the house, the kiosk and the end nothing moves. Now a frame is
     drawn only when something that is seen changed: camera, light beam, a lit window, a texture that arrived, a size.
     The helix, the slot and the wheel are alive all the time and are drawn as before.
  R2 the page went on working while its frame was outside the screen.
EVERY FRAME
  F1 three 1024 shadow maps were redrawn together whenever any one of the three stands was near. Now each one only when its own
     stand is shown and something in it moved.
  F2 the picture went through three multisampled half-float buffers (scene, bloom added back, output) and depth was resolved
     for nobody. Now one; the bloom, the tone curve and the vignette are one last shader.
  F3 97 bulbs, 32 window panes, the parts of the slot, the wheel, the lamps and the searchlight were separate draws: one mesh
     per material and rigid part. The far city was cut into 116 pieces for 17 thousand triangles.
START
  S1 shaders were built for the wrong target (the screen instead of the half-float buffer), so nearly all of them were built
     again inside the first frames. Now each is built once, ahead, in the driver's own threads.
  S2 the scene was drawn behind the closed loader.
  S3 after the loader: three reflection probes in one frame, then 71 whole views to warm things up. Now one cube face a frame,
     and every mesh is touched once.
  S4 a poster picture was downloaded, decoded and uploaded up to four times; textures were uploaded several in a frame.
LOAD
  L1 the model of the street was asked for only after the 240 KB script had arrived and run and the fonts were in.
  L2 the script blocked the page, and was also loaded where it is never used (no graphics card, crawlers).
  L3 a WebGL context was made only to read the card's name and thrown away. It is now the one the street is drawn with.
PAGE
  P1 loops of invisible things (tap rings, the scroll hint) kept running; the closed game window kept its blur.

Every patch is an exact, unique string replacement; the script stops if an anchor is not found exactly once.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(HERE, '..', '..', 'lamplight')

LIB = r'''
/* ---- speed helpers ---- */
/* tqV: something that can be seen has changed; tqW: the set of objects has changed; tqX: every shadow has to be drawn again */
var tqR=null,tqFree=1,tqW=0,tqX=0,tqFr=()=>new Promise(r=>requestAnimationFrame(r)),tqT=0,tqStep=async()=>{tqFree||performance.now()-tqT<4||(await tqFr(),tqT=performance.now())};
for(let k of["add","remove"]){let f=Wt.prototype[k];Wt.prototype[k]=function(...a){return tqV++,tqW++,f.apply(this,a)}}
/* one picture, one download, one texture on the card; after the loader at most one large picture is sent to the card per frame */
var tqTx={},tqQ=[],tqOn=0,tqUp=(t,s)=>{tqQ.push([t,s]);tqOn||(tqOn=1,requestAnimationFrame(tqPump))},tqPump=()=>{let px=0;for(;tqQ.length&&(tqFree||px<2e6);){let[t,s]=tqQ.shift();t.image=s;t.needsUpdate=!0;px+=s.width*s.height;tqR&&tqR.initTexture(t)}tqQ.length?requestAnimationFrame(tqPump):tqOn=0};
var tqSend=async L=>{let px=0;for(let t of L){let i=t.image;if(!i||i.complete===!1||!i.width||!t.version||tqR.properties.get(t).__version===t.version)continue;tqR.initTexture(t);px+=i.width*i.height;!tqFree&&px>1e6&&(px=0,await tqFr())}};
var tqSeen=(I,f)=>I.traverseVisible?I.traverseVisible(f):I.traverse(f),tqTex=I=>{let Z=new Set;tqSeen(I,o=>{o.material&&[].concat(o.material).forEach(m=>{for(let k in m){let t=m[k];t&&t.isTexture&&!t.isRenderTargetTexture&&Z.add(t)}})});return[...Z]};
/* build shaders for the buffer they are drawn into, in the driver's own threads, then read their tables a few at a time */
var tqWarm=async(I,cam,scene,rt)=>{let r=tqR,a=r.getRenderTarget(),S,P=new Set;r.setRenderTarget(rt);try{S=r.compile({traverse:f=>tqSeen(I,f),traverseVisible(){}},cam,scene||I)}finally{r.setRenderTarget(a)}
  S.forEach(m=>{let q=r.properties.get(m).programs;q&&q.forEach(p=>P.add(p))});for(;[...P].some(p=>!p.isReady());)await new Promise(z=>setTimeout(z,10));for(let p of P)await tqStep(),p.getUniforms(),p.getAttributes()};
var tqFake=L=>{let g=new Qn,M=L.map(m=>new De(g,m));return{traverse:f=>M.forEach(f)}},tqQuads=(L,g=IE)=>{let G=new Ht;L.forEach(m=>G.add(new De(g,m)));return G};
/* one mesh per material and rigid part: the same triangles in the same order, only fewer calls */
var tqArr=a=>{let i=a.isInterleavedBufferAttribute,d=i?a.data.array:a.array;return{d,s:i?a.data.stride:a.itemSize,o:i?a.offset:0,k:a.normalized?d instanceof Int8Array?1/127:d instanceof Int16Array?1/32767:d instanceof Uint16Array?1/65535:d instanceof Uint8Array?1/255:1:1}};
var tqMerge=L=>{let nv=0,ni=0,G=new _t;for(let{g}of L)nv+=g.attributes.position.count,ni+=g.index?g.index.count:g.attributes.position.count;
  for(let k in L[0].g.attributes){let w=L[0].g.attributes[k].itemSize,O=new Float32Array(nv*w),p=0;for(let{g,m}of L){let A=g.attributes[k],{d,s,o,k:c}=tqArr(A),n=A.count,j=o;
      if(k==="position"||k==="normal"){let e=k==="position"?m.elements:new ot().copy(m).invert().transpose().elements,t=k==="position"?1:0;
        for(let i=0;i<n;i++,j+=s,p+=3){let x=d[j]*c,y=d[j+1]*c,z=d[j+2]*c;if(t){O[p]=e[0]*x+e[4]*y+e[8]*z+e[12];O[p+1]=e[1]*x+e[5]*y+e[9]*z+e[13];O[p+2]=e[2]*x+e[6]*y+e[10]*z+e[14]}
          else{x<-1&&(x=-1);y<-1&&(y=-1);z<-1&&(z=-1);let a=e[0]*x+e[4]*y+e[8]*z,b=e[1]*x+e[5]*y+e[9]*z,q=e[2]*x+e[6]*y+e[10]*z,l=1/(Math.sqrt(a*a+b*b+q*q)||1);O[p]=a*l;O[p+1]=b*l;O[p+2]=q*l}}}
      else for(let i=0;i<n;i++,j+=s)for(let q=0;q<w;q++)O[p++]=d[j+q]*c}G.setAttribute(k,new Lt(O,w))}
  let X=nv>65535?new Uint32Array(ni):new Uint16Array(ni),v=0,x=0;for(let{g,m}of L){let I=g.index&&g.index.array,n=I?I.length:g.attributes.position.count,f=m.determinant()<0;for(let i=0;i<n;i+=3){let a=I?I[i]:i,b=I?I[i+1]:i+1,c=I?I[i+2]:i+2;X[x+i]=a+v;X[x+i+1]=(f?c:b)+v;X[x+i+2]=(f?b:c)+v}x+=n;v+=g.attributes.position.count}
  G.setIndex(new Lt(X,1));return G};
/* positions as plain numbers, exactly what getX, getY, getZ return */
var tqXYZ=A=>{let n=A.count,O=new Float64Array(n*3),{d,s,o}=tqArr(A);if(A.normalized&&d instanceof Int16Array)for(let i=0,j=o,p=0;i<n;i++,j+=s)for(let q=0;q<3;q++)O[p++]=Math.max(d[j+q]/32767,-1);else for(let i=0,p=0;i<n;i++)O[p++]=A.getX(i),O[p++]=A.getY(i),O[p++]=A.getZ(i);return O};
/* parts: groups that move as one piece; keep: meshes that stay on their own; ray: meshes the pointer looks for, they stay in place but are not drawn */
/* the bulbs of one part: one mesh, the brightness of each bulb in a small table instead of a material of its own */
var tqGlow=L=>{let n=L.length,U={value:new Float32Array(n)},g=tqMerge(L),I=new Float32Array(g.attributes.position.count),p=0,a=L[0].o.material,M=a.clone(),f=a.onBeforeCompile;L.forEach(({g},i)=>{let c=g.attributes.position.count;I.fill(i,p,p+c);p+=c});g.setAttribute("tqI",new Lt(I,1));M.emissiveIntensity=1;
  M.onBeforeCompile=(s,r)=>{f(s,r);s.uniforms.tqE=U;s.vertexShader=s.vertexShader.replace("#include <common>",`#include <common>\nattribute float tqI; uniform float tqE[${n}]; varying float vTq;`).replace("#include <begin_vertex>","#include <begin_vertex>\nvTq = tqE[int(tqI + 0.5)];");s.fragmentShader=s.fragmentShader.replace("#include <common>","#include <common>\nvarying float vTq;").replace("totalEmissiveRadiance *= 0.18","totalEmissiveRadiance *= vTq; totalEmissiveRadiance *= 0.18")};
  M.customProgramCacheKey=()=>"tqbulb"+n;let B=new De(g,M);B.onBeforeRender=()=>{for(let i=0;i<n;i++)U.value[i]=L[i].o.material.emissiveIntensity};return B};
var tqJoin=async p=>{if(!p)return;let keep=new Set(p.keep),ray=new Set(p.ray),parts=new Set(p.parts),glow=new Set(p.glow);for(let part of parts){let by=new Map,ok=/^(position|normal|uv\d?)$/,walk=(o,m)=>{for(let c of o.children){if(parts.has(c)||!c.visible)continue;c.matrixAutoUpdate&&c.updateMatrix();let q=new ot().multiplyMatrices(m,c.matrix),t=c.material;
        if(c.isMesh&&!c.isInstancedMesh&&!c.children.length&&!keep.has(c)&&!Array.isArray(t)&&t.visible&&(!t.transparent||t.blending===mi)){let a=Object.keys(c.geometry.attributes).sort();if(a.every(z=>ok.test(z))){let k=[glow.has(c)?"glow":t.id,c.castShadow,c.receiveShadow,c.renderOrder,c.frustumCulled,c.userData.group,a].join();by.has(k)||by.set(k,[]);by.get(k).push({g:c.geometry,m:q,o:c})}}
        walk(c,q)}};walk(part,new ot);
    for(let L of by.values()){if(L.length<2)continue;await tqStep();let o=L[0].o,M=glow.has(o)?tqGlow(L):new De(tqMerge(L),o.material);M.castShadow=o.castShadow;M.receiveShadow=o.receiveShadow;M.renderOrder=o.renderOrder;M.frustumCulled=o.frustumCulled;o.userData.group&&(M.userData.group=o.userData.group);M.name=o.name+" +"+(L.length-1);M.matrixAutoUpdate=!1;for(let{o:z}of L)ray.has(z)?(z.visible=!1,z.updateMatrix(),z.matrixAutoUpdate=!1):z.parent.remove(z);part.add(M)}}};
var tqPut=(M,i,m)=>{let a=M.instanceMatrix.array,e=m.elements,c=!1;for(let j=0,k=i*16;j<16;j++){let v=Math.fround(e[j]);a[k+j]!==v&&(a[k+j]=v,c=!0)}return c};
/* does this shadow have to be drawn again? Only if something that casts it has moved, appeared or gone since it was last drawn */
/* a move of less than 0.00003 units is a two-hundredth of a shadow pixel */
var tqOnly=null,tqShade=root=>{let L=[],E=[],v=-1,x=-1,S=new Float64Array(0);return cam=>{let ch=x!==tqX;x=tqX;if(v!==tqW){v=tqW;L=[];E=[];root.traverse(o=>{if(o.isMesh&&o.castShadow){let g=o.geometry;g.boundingSphere||g.computeBoundingSphere();L.push(o);E.push(3e-5/Math.max(1,g.boundingSphere.radius+g.boundingSphere.center.length()))}});S.length!==L.length*18&&(S=new Float64Array(L.length*18),ch=!0)}
  for(let i=0,k=0;i<L.length;i++,k+=18){let o=L[i],m=o.matrixWorld.elements,s=o.layers.test(cam.layers)?1:0;for(let p=o;p&&s;p=p.parent)p.visible||(s=0);let c=o.geometry.id+(o.isInstancedMesh?o.count*1e6+o.instanceMatrix.version*1e9:0);if(S[k]!==s||s&&S[k+1]!==c)ch=!0;S[k]=s;S[k+1]=c;if(s)for(let j=0;j<16&&!ch;j++)Math.abs(m[j]-S[k+2+j])>E[i]&&(ch=!0)}
  if(ch)for(let i=0,k=0;i<L.length;i++,k+=18){let m=L[i].matrixWorld.elements;for(let j=0;j<16;j++)S[k+2+j]=m[j]}return ch}};
'''


class File:
    def __init__(self, name):
        self.path = os.path.join(SITE, name)
        self.s = open(self.path, encoding='utf-8').read()

    def rep(self, old, new, tag, count=1):
        n = self.s.count(old)
        assert n == count, f'{tag}: anchor found {n} times: {old[:90]}'
        self.s = self.s.replace(old, new)

    def save(self):
        open(self.path, 'w', encoding='utf-8').write(self.s)


def script():
    f = File('js/lamplight.js'); r = f.rep

    # ---- what counts as a change
    r('(()=>{var Jb=Object.defineProperty;', '(()=>{var tqV=0,Jb=Object.defineProperty;', 'R1 counter')
    r('set needsUpdate(e){e===!0&&this.version++}', 'set needsUpdate(e){e===!0&&(this.version++,tqV++)}', 'R1 updates', 5)
    r('set needsUpdate(e){e===!0&&(this.version++,this.source.needsUpdate=!0)}', 'set needsUpdate(e){e===!0&&(this.version++,tqV++,this.source.needsUpdate=!0)}', 'R1 textures')
    r('function zb(r){', LIB + 'function zb(r){', 'helpers')

    # ---- downloads and textures
    r('if(!/\\.glbz$|^data:/.test(e))return r.load(e,t,void 0,i);fetch(e).then(', 'if(!/\\.glbz$|^data:/.test(e))return r.load(e,t,void 0,i);let tq=window.__tqPre&&__tqPre[e];tq&&delete __tqPre[e];(tq||fetch(e)).then(', 'L1 the head has already asked for it')
    r('.then(s=>{n.image=s,n.needsUpdate=!0}).catch(()=>mb.load(r,', '.then(s=>tqUp(n,s)).catch(()=>mb.load(r,', 'S4 queue')
    r('g=(I,N=!0,O=!1)=>{let Z=Ad(I,{flip:O});return N&&(Z.colorSpace=Ct),Z.anisotropy=16,Z}', 'g=(I,N=!0,O=!1)=>{let K=I+N+O;if(tqTx[K])return tqTx[K];let Z=tqTx[K]=Ad(I,{flip:O});return N&&(Z.colorSpace=Ct),Z.anisotropy=16,Z}', 'S4 one texture per picture')
    r('return O.material.map&&(O.material.map.flipY=!0),O.position.set(...I.c)', 'return O.material.map&&!bE&&(O.material.map=O.material.map.clone(),O.material.map.flipY=!0),O.position.set(...I.c)', 'S4 the flag has no effect on bitmaps')

    # ---- renderer
    r('h=new Aa({canvas:e,antialias:!1,powerPreference:"high-performance"});', 'h=tqR=new Aa({canvas:e,antialias:!1,powerPreference:"high-performance"});h.debug.checkShaderErrors=!1;', 'S1 no status query')
    r('g=this;this.enabled=!1,this.autoUpdate=!0', 'g=this;this.tq=[o,d,f],this.enabled=!1,this.autoUpdate=!0', 'S1 shadow materials')
    r('if(W.autoUpdate===!1&&W.needsUpdate===!1)continue;', 'if(W.autoUpdate===!1&&W.needsUpdate===!1||tqOnly&&W!==tqOnly||W.tq&&!W.tq(R))continue;', 'F1 one shadow at a time')
    r('this.renderToScreen?(e.setRenderTarget(null),this._fsQuad.render(e)):(e.setRenderTarget(n),this._fsQuad.render(e)),e.setClearColor(this._oldClearColor,this._oldClearAlpha)',
      'this.out||(this.renderToScreen?(e.setRenderTarget(null),this._fsQuad.render(e)):(e.setRenderTarget(n),this._fsQuad.render(e))),e.setClearColor(this._oldClearColor,this._oldClearAlpha)', 'F2 bloom stays out of the scene buffer')

    # ---- prepare(): shaders, textures, then the scene
    a = f.s.index('o=(I,N)=>{let O=()=>{try{N()}'); b = f.s.index(',c=window.__wlog=window.__wlog||[]')
    r(f.s[a:b], 'o=(I,N)=>{let O=()=>{tqV++;tqW++;try{N()}catch(ft){console.error(ft)}};return tqWarm(I,d,u,A.renderTarget2).then(()=>tqSend(tqTex(I))).catch(ft=>console.error(ft)).then(O)}', 'S1 prepare')

    # ---- the street
    r('Z.userData.name==="BAKE_KIT"||Z.userData.name==="BAKE_CITY")&&O.push(Z)}),O.forEach(Z=>fe(Z,8))}kd.then(()=>o(I.scene,()=>{u.add(I.scene),j=!0,X(),',
      'Z.userData.name==="BAKE_KIT"||Z.userData.name==="BAKE_CITY")&&O.push(Z)}),O.forEach(Z=>fe(Z,Z.userData.name==="BAKE_CITY"?3:8))}'
      'let tqK=[];I.scene.traverse(O=>{O.isMesh&&/^BAKE_(KIT|CITY)$/.test(O.userData.name)&&tqK.push(O)});let tqM=tqJoin({parts:[I.scene],keep:tqK,ray:k});'
      'kd.then(()=>tqM).then(()=>o(I.scene,()=>{u.add(I.scene),j=!0,X(),tqGo=1,tqFree=0,', 'F3 city, panes; S2')
    r('()=>{X(),r.onReady&&r.onReady()}', '()=>{X(),tqGo=1,tqFree=0,r.onReady&&r.onReady()}', 'S2 without the model')
    r('pe.add(I.scene)});let nt=Ye(0,', 'tqJoin({parts:[I.scene]}).then(()=>kd).then(()=>o(I.scene,()=>pe.add(I.scene)))});let nt=Ye(0,', 'F3 searchlight')
    r('n(x.scene,()=>{b.add(x.scene),_(b)})', 'tqJoin({parts:[x.scene]}).then(()=>n(x.scene,()=>{b.add(x.scene),_(b)}))', 'F3 places')
    r('Z.position.set(I,0,N),Z.rotation.y=O*Math.PI/2,u.add(Z);', 'Z.position.set(I,0,N),Z.rotation.y=O*Math.PI/2,tqLG.add(Z);', 'F3 lamps in one group')
    r('let Oe=[[7.4,-.9,1]', 'let tqLG=new Ht;u.add(tqLG);let Oe=[[7.4,-.9,1]', 'F3 lamp group')
    r('(O=Z)}),O&&Oe.forEach(Z=>Z.userData.attach(O)),I()}', '(O=Z)});if(!O)return I();let tqF=Oe.map(Z=>(Z.userData.attach(O),Z.children[Z.children.length-1]));tqF.forEach(Z=>Z.visible=!1);kd.then(()=>o({traverse:Z=>tqF.forEach(he=>he.traverse(Z))},()=>{})).then(async()=>{tqF.forEach(Z=>Z.visible=!0);let Z=[];tqF.forEach(he=>he.traverse(Be=>{Be.isMesh&&Be.material.name==="Lamp Glass"&&Z.push(Be)}));await tqJoin({parts:[tqLG],keep:Z});tqV++;I()})}', 'F3 lamps')

    # cutting the houses and the kit into pieces: the same pieces, computed on flat arrays
    a = f.s.index('function W(I,N,O,Z){let Pe=I.geometry'); b = f.s.index('let Re=new ds;Re.setMeshoptDecoder', a)
    r(f.s[a:b], r"""function tqCut(I,N){let O=I.geometry,Z=O.index;if(!Z)return;let A=O.attributes.position,Pe=tqXYZ(A),e=I.matrixWorld.elements,n=A.count,F=new Uint8Array(n);
  for(let i=0,p=0;i<n;i++,p+=3){let x=Pe[p],y=Pe[p+1],z=Pe[p+2],w=1/(e[3]*x+e[7]*y+e[11]*z+e[15]);F[i]=N((e[0]*x+e[4]*y+e[8]*z+e[12])*w,(e[1]*x+e[5]*y+e[9]*z+e[13])*w,(e[2]*x+e[6]*y+e[10]*z+e[14])*w)?1:0}
  let S=Z.array,m=0,T=n>65535?new Uint32Array(S.length):new Uint16Array(S.length);for(let i=0;i<S.length;i+=3)F[S[i]]&&F[S[i+1]]&&F[S[i+2]]||(T[m++]=S[i],T[m++]=S[i+1],T[m++]=S[i+2]);m<S.length&&O.setIndex(new Lt(T.slice(0,m),1))}
function W(I,N,O,Z){tqCut(I,(x,y,z)=>{let a=x-N.x,b=y-N.y,c=z-N.z;return Math.sqrt(a*a+b*b+c*c)<O&&y>Z})}
function oe(I,N,O){tqCut(I,(x,y,z)=>(x-N)**2+(z-O)**2<.36&&y<1.3)}
function fe(I,N){let O=I.geometry,Z=O.attributes.position,Pe=O.index;if(!Pe||!I.parent)return;O.computeBoundingBox();let he=O.boundingBox,Be=(he.max.x-he.min.x)/N||1,tt=(he.max.z-he.min.z)/N||1,Ke=Pe.array,P=tqXYZ(Z),n=Ke.length/3,cell=new Uint16Array(n),at=new Map;
  for(let i=0,k=0;i<n;i++,k+=3){let a=Ke[k]*3,b=Ke[k+1]*3,c=Ke[k+2]*3,x=P[a]+P[b]+P[c],z=P[a+2]+P[b+2]+P[c+2],q=Math.min(N-1,Math.floor((x/3-he.min.x)/Be))*N+Math.min(N-1,Math.floor((z/3-he.min.z)/tt)),g=at.get(q);g||at.set(q,g={n:0,m:0,id:at.size,T:null,r:0,b:[1/0,1/0,1/0,-1/0,-1/0,-1/0]});g.n+=3;cell[i]=g.id}
  if(at.size<2)return;let G=[...at.values()];for(let g of G)g.T=Z.count>65535?new Uint32Array(g.n):new Uint16Array(g.n);
  for(let i=0,k=0;i<n;i++){let g=G[cell[i]],b=g.b;for(let j=0;j<3;j++,k++){let v=Ke[k];g.T[g.m++]=v;v*=3;for(let q=0;q<3;q++){let w=P[v+q];w<b[q]&&(b[q]=w);w>b[q+3]&&(b[q+3]=w)}}}
  for(let g of G){let b=g.b;g.x=(b[0]+b[3])*.5;g.y=(b[1]+b[4])*.5;g.z=(b[2]+b[5])*.5;let T=g.T,r=0;for(let i=0;i<T.length;i++){let v=T[i]*3,x=g.x-P[v],y=g.y-P[v+1],z=g.z-P[v+2],w=x*x+y*y+z*z;w>r&&(r=w)}
    let R=new _t;for(let k in O.attributes)R.setAttribute(k,O.attributes[k]);R.setIndex(new Lt(T,1));R.boundingBox=new un(new C(b[0],b[1],b[2]),new C(b[3],b[4],b[5]));R.boundingSphere=new yn(new C(g.x,g.y,g.z),Math.sqrt(r));
    let M=new De(R,I.material);M.name=I.name,M.userData={...I.userData},M.castShadow=I.castShadow,M.receiveShadow=I.receiveShadow,M.renderOrder=I.renderOrder,M.matrixAutoUpdate=!1,M.matrix.copy(I.matrix),M.matrix.decompose(M.position,M.quaternion,M.scale),I.parent.add(M)}I.parent.remove(I)}
""", 'L5 cutting')

    # ---- slot and wheel
    r('space:S,size:', 'tqParts:{parts:[E,pe].filter(Boolean),keep:[Qe,...P].filter(Boolean),ray:Gt,glow:ne},space:S,size:', 'F3 slot parts')
    r('space:p,size:', 'tqParts:{parts:[v,x,S].filter(Boolean),keep:[X,oe,ze],glow:c.meshes.filter(Ae=>Ae.userData.matKey==="Bulb")},space:p,size:', 'F3 wheel parts')
    r('St.ready.then(O=>{if(nn(N),o(N,()=>{dt.add(N),dt.visible=!0,qo=!0,Ur=""}),', 'St.ready.then(O=>{if(nn(N),tqA.push(tqJoin(O&&O.tqParts).catch(()=>{}).then(()=>o(N,()=>{dt.add(N),dt.visible=!0,qo=!0,Ur=""}))),', 'F3 slot')
    r('mt.ready.then(O=>{if(nn(N),o(N,()=>{qt.add(N),qt.visible=!0,jo=!0,Ur=""}),', 'mt.ready.then(O=>{if(nn(N),tqA.push(tqJoin(O&&O.tqParts).catch(()=>{}).then(()=>o(N,()=>{qt.add(N),qt.visible=!0,jo=!0,Ur=""}))),', 'F3 wheel')

    r('We.compose(rt.p,rt.q,Oe),Ne.setMatrixAt(Ge,We)}Ne.count=be.length,Ne.instanceMatrix.needsUpdate=!0,Ne.computeBoundingSphere()', 'We.compose(rt.p,rt.q,Oe),tqPut(Ne,Ge,We)&&(tqC=!0)}(tqC||Ne.count!==be.length)&&(Ne.count=be.length,Ne.instanceMatrix.needsUpdate=!0,Ne.computeBoundingSphere())', 'F1 coins that lie still')
    r('let Ie=Math.min(Q,1/30);for(let Ge=0;Ge<be.length;Ge++)', 'let Ie=Math.min(Q,1/30),tqC=!1;for(let Ge=0;Ge<be.length;Ge++)', 'F1 coins 2')

    # ---- shadows
    r('let Me=(I,N,O,Z)=>{let Pe=new De(N,new pa(', '[[_e,Fe.group],[J,()=>dt],[He,()=>qt]].forEach(([I,N])=>{let O=I.children.find(Pe=>Pe.isSpotLight&&Pe.castShadow),Z=null;O.shadow.tq=Pe=>(Z=Z||tqShade(typeof N=="function"?N():N))(Pe),tqSh.push(O.shadow)});let Me=(I,N,O,Z)=>{let Pe=new De(N,new pa(', 'F1 who casts what')
    r('F=Ye(2.7,17.66,1.6),k=[],', 'F=Ye(2.7,17.66,1.6),tqSh=[],tqA=[],tqGo=0,tqPm=0,tqO={},k=[],', 'state')

    # ---- one buffer, one last shader
    ms = 'samples:innerWidth<700?0:(devicePixelRatio||1)>=1.5?2:4'
    r('let A=new rr(h,new dn(1,1,{type:An,%s}));A.addPass(new ar(u,d));let H=new dn(1,1,{type:An,%s})' % (ms, ms),
      'let A=new rr(h,new dn(1,1,{type:An,depthBuffer:!1}));A.renderTarget2=A.readBuffer=new dn(1,1,{type:An,%s,resolveDepthBuffer:!1});A.addPass(new ar(u,d));let H=new dn(1,1,{type:An,%s,resolveDepthBuffer:!1})' % (ms, ms), 'F2 buffers')
    a = f.s.index('A.addPass(z),A.addPass(new or),A.addPass(new Ca({'); b = f.s.index('let ye=A.passes[A.passes.length-1];')
    r(f.s[a:b], 'z.out=!0,A.addPass(z),A.addPass(new Ca(new ma({uniforms:{tDiffuse:{value:null},tBloom:{value:z.renderTargetsHorizontal[0].texture},toneMappingExposure:{value:1},k:{value:zt.contrast*.6}},'
      'vertexShader:"precision highp float; attribute vec3 position; attribute vec2 uv; varying vec2 vUv; void main(){ vUv = uv; gl_Position = vec4(position.xy, 0., 1.); }",'
      'fragmentShader:`precision highp float; uniform sampler2D tDiffuse; uniform sampler2D tBloom;\n#include <tonemapping_pars_fragment>\n#include <colorspace_pars_fragment>\n'
      'uniform float k; uniform vec2 vc; uniform float va; uniform float asp; varying vec2 vUv; void main(){ vec4 c = texture2D(tDiffuse, vUv); vec4 b = texture2D(tBloom, vUv); c.rgb += b.rgb * b.a; c.rgb = ACESFilmicToneMapping(c.rgb); c = sRGBTransferOETF(c); '
      'vec3 s = c.rgb * c.rgb * (3.0 - 2.0 * c.rgb); vec3 o = mix(c.rgb, s, k); vec2 d = (vUv - vc) * vec2(asp, 1.0); float v = smoothstep(0.32, 1.25, length(d)); gl_FragColor = vec4(o * (1.0 - va * v), 1.0); }`})));', 'F2 last shader')
    r('ye.uniforms.asp={value:1.6};', 'ye.uniforms.asp={value:1.6};ye.renderToScreen=!0;'
      'function tqDraw(){let I=A.renderTarget2,N=I;A.passes[0].render(h,null,I),q.enabled&&(q.render(h,N=A.renderTarget1,I)),z.render(h,null,N),ye.uniforms.toneMappingExposure.value=h.toneMappingExposure,ye.render(h,null,N)}'
      # what the picture depends on, compared with the last picture that was drawn
      'let tqN=-1,tqU="",tqQn=-1,tqLa=null,tqEx=0,tqD=Ye(1e9,0,0),tqM4=new Float64Array(32),tqDr=!1,tqLive=!1,tqCal=!0,tqVis=!0;'
      'function tqLook(I){let N=d.matrixWorld.elements,O=d.projectionMatrix.elements,Z=!!I||q.enabled||tqLive||Hd&&tqCal&&ke>1||tqV!==tqN||Ur!==tqU||qn!==tqQn||La!==tqLa||h.toneMappingExposure!==tqEx||D.distanceToSquared(tqD)>2.5e-5;'
      'for(let Pe=0;Pe<16&&!Z;Pe++)Z=N[Pe]!==tqM4[Pe]||O[Pe]!==tqM4[Pe+16];if(!Z)return!1;for(let Pe=0;Pe<16;Pe++)tqM4[Pe]=N[Pe],tqM4[Pe+16]=O[Pe];return tqN=tqV,tqU=Ur,tqQn=qn,tqLa=La,tqEx=h.toneMappingExposure,tqD.copy(D),!0}'
      'new IntersectionObserver(I=>{tqVis=I[I.length-1].isIntersecting,tqV++}).observe(e);for(let I of["visibilitychange","pageshow"])(I[0]==="v"?document:window).addEventListener(I,()=>{tqV++});e.addEventListener("webglcontextrestored",()=>{tqV++,tqX++});setTimeout(()=>{tqGo=1},25e3);', 'R1 is there anything new to draw')
    r('let N=an/Vt;Vt=0,an=0,', 'let N=an/Vt;Vt=0,an=0,tqCal=N<40&&ke>1,', 'R1 keep measuring while the card is too slow')
    r('addEventListener("resize",sn),_.compileEquirectangularShader();', 'addEventListener("resize",()=>{tqV++,tqX++,(innerWidth!==Se||Math.min(innerHeight,4096,Math.max(2e3,3*screen.height))!==Le||Math.min(devicePixelRatio||1,Se<700?1:1.75)!==Ze)&&sn()}),_._setSize(512),_._allocateTargets().dispose(),_._equirectMaterial=W0(),tqWarm(tqQuads([_._equirectMaterial,_._blurMaterial],_._lodPlanes[0]),Rp,null,z.renderTargetBright).catch(()=>{}).then(()=>{tqPm=1});', 'R1 a size event without a new size; S1 prefilter')
    r('Z=""+ +O.shop+', 'Z=(tqO=O,"")+ +O.shop+', 'R1 what is shown')

    # ---- the frame
    r('function Fm(){requestAnimationFrame(Fm);let I=Dm.getDelta()', 'function Fm(){if(requestAnimationFrame(Fm),!tqVis)return;let I=Dm.getDelta()', 'R2 frame outside the screen')
    r('Hd&&!document.hidden&&I<.25&&bt(I)', 'Hd&&tqDr&&!document.hidden&&I<.25&&bt(I)', 'R1 measure drawn frames only')
    r('p.image&&(v=_.fromEquirectangular(p).texture,u.environment=v)', 'p.image&&tqPm&&(v=_.fromEquirectangular(p).texture,u.environment=v,tqV++)', 'R1 environment')
    r('Zt.forEach(lt=>{Ia(lt.id,1.6)&&lt.fn(N)}),', '(()=>{let lt=tqV;Zt.forEach(It=>{Ia(It.id,1.6)&&It.fn(N)}),tqLive=Ia("dna1",2.6)&&tqO.shop||Ia("diner",1.6)&&tqO.slot||Ia("square",1.6)&&tqO.wheel,tqLive||(tqV=lt)})(),', 'R1 live stands')
    r('window.__noRender||(A.render(N),ph&&(ph=!1,q.enabled=!1))', '(tqDr=!window.__noRender&&!!tqGo&&tqLook(Be))&&(tqDraw(),ph&&(ph=!1,q.enabled=!1))', 'R1 draw')
    r('N=()=>v?I():setTimeout(N,100);N()', 'N=()=>v?I():setTimeout(N,16);N()', 'L1 do not wait a tenth of a second')

    # ---- after the loader
    a = f.s.index('function Wb(){let I=new sa(256'); b = f.s.index('[["city",ie],["places",B.ready]')
    r(f.s[a:b], r'''async function Wb(){let I=new sa(256,{type:An}),N=new ia(.05,80,I),G1=new Is(h);N.coordinateSystem=h.coordinateSystem,N.updateCoordinateSystem(),G1._setSize(256),G1._allocateTargets().dispose(),G1._cubemapMaterial=X0();
  await tqWarm(tqQuads([G1._blurMaterial,G1._cubemapMaterial],G1._lodPlanes[0]),Rp,null,I);
  for(let[Z,Pe,he,Be,tt]of[[J,Ye(.35,1.25,2.4),dt,"DINER",[dt]],[He,Ye(0,2.1,1.6),qt,"STAGE",[qt]],[_e,Ye(0,3.2,3.2),Fe.group,"SHOP",[Fe.group]]]){Z.localToWorld(N.position.copy(Pe)),N.updateMatrixWorld();
    for(let ft=0;ft<6;ft++){await tqFr();let Ke=he.visible;he.visible=!1,h.setRenderTarget(I,ft),h.render(u,N.children[ft]),h.setRenderTarget(null),he.visible=Ke}
    await tqFr();let Ke=G1.fromCubemap(I.texture).texture,je=new Set,et=new Set;tt.forEach(lt=>lt.traverseVisible(It=>{It.isMesh&&[].concat(It.material).forEach(Tt=>{Tt&&"envMap"in Tt&&Tt.isMeshStandardMaterial&&je.add(Tt)})})),B.root.traverse(lt=>{lt.isMesh&&lt.userData.group===Be&&lt.material&&lt.material.isMeshStandardMaterial&&lt.material.lightMap&&et.add(lt.material)});
    /* the shaders for the new reflections are built first, only then are the materials switched over */
    let Rt=[...je,...et],Yt=Rt.map(lt=>lt.envMap),q1=[];tt.concat(B.root).forEach(lt=>lt.traverseVisible(It=>{It.isMesh&&[].concat(It.material).some(Tt=>Rt.includes(Tt))&&q1.push(It)}));Rt.forEach(lt=>{lt.envMap=Ke});let q2=tqWarm({traverse:lt=>q1.forEach(lt)},d,u,A.renderTarget2);Rt.forEach((lt,It)=>{lt.envMap=Yt[It]}),await q2;
    Rt.forEach(lt=>{lt.envMap=Ke,et.has(lt)&&(lt.envMapIntensity=.75)}),tqV++}
  I.dispose(),G1.dispose(),l("probes")}
async function Xb(){if(Um)return;Um=!0,l("warm:start");await Promise.all(tqA);try{await Wb()}catch(Ke){console.error(Ke)}
  /* everything that no frame has needed yet: shadow, blur and transition shaders, textures, the geometry of every mesh, the second view of the transition */
  try{let I=h.shadowMap.tq;for(let Ke of I)Ke.defines&&"VSM_SAMPLES"in Ke.defines&&(Ke.defines.VSM_SAMPLES=10);let N=new rs(new Qn,I[0],1),O=new dn(1,1),Ke={traverseVisible:je=>u.traverseVisible(je)},je=[];for(let et of[vi,ai])I[0].side=et,je.push(tqWarm({traverse:Rt=>[new De(new Qn,I[0]),N,new De(IE,I[1]),new De(IE,I[2])].forEach(Rt)},d,Ke,O));await Promise.all(je),O.dispose();
    await tqWarm(tqQuads([q.material]),PE,null,A.renderTarget1);await tqWarm(u,d,null,A.renderTarget2);l("warm:compiled");await tqSend(tqTex(u));l("warm:tex");
    let Z=new dn(64,64,{type:An,samples:A.renderTarget2.samples,resolveDepthBuffer:!1}),Pe=d.clone(),he=[];Pe.clearViewOffset(),Pe.layers.set(5),u.traverse(Ke=>{Ke.isLight?Ke.layers.enable(5):Ke.isMesh&&he.push(Ke)});
    for(let Ke=0;Ke<he.length;){let je=[],et=0;for(;Ke<he.length&&je.length<40&&et<3e4;){let Rt=he[Ke++],Yt=1;for(let lt=Rt;lt;lt=lt.parent)lt.visible||(Yt=0);Yt&&(je.push([Rt,Rt.frustumCulled]),Rt.frustumCulled=!1,Rt.layers.enable(5),et+=Rt.geometry.index?Rt.geometry.index.count/3:0)}await tqFr();h.setRenderTarget(Z),h.render(u,Pe),h.setRenderTarget(null),je.forEach(([Rt,Yt])=>{Rt.frustumCulled=Yt,Rt.layers.disable(5)})}
    Pe.layers.set(0),Pe.near=.1,Pe.far=.11,Pe.updateProjectionMatrix();for(let Ke of tqSh){await tqFr();tqOnly=Ke,h.shadowMap.needsUpdate=!0,h.setRenderTarget(Z),h.render(u,Pe),h.setRenderTarget(null),tqOnly=null}
    Z.dispose(),h.initRenderTarget(H),l("warm:views")}catch(Ke){tqOnly=null,h.setRenderTarget(null),console.error(Ke)}
  Hd=!0,window.__lampWarm=!0,q.uniforms.progress.value=1,q.enabled=!0,ph=!0}
''', 'S3 warm-up in small pieces')
    # shaders of the street are built while its model travels
    r('Gt=Promise.all([ie,B.ready,pt,kd])', 'kd.then(()=>{tqWarm(u,d,null,A.renderTarget2).catch(()=>{}),tqWarm(tqFake(Object.values(w)),d,u,A.renderTarget2).catch(()=>{}),tqWarm(tqQuads([z.materialHighPassFilter,...z.separableBlurMaterials,z.compositeMaterial]),PE,null,z.renderTargetBright).catch(()=>{}),tqWarm(tqQuads([ye.material]),PE,null,null).catch(()=>{})}),Gt=Promise.all([ie,B.ready,pt,kd])', 'S1 compile while the model travels')
    f.save()


def page():
    f = File('index.html'); r = f.rep

    # ---- head: is there a graphics card? If so, ask for the big files at once and keep the context that was made to find out
    a = f.s.index("(function(){var d=document.documentElement,soft="); b = f.s.index('</script>', a)
    r(f.s[a:b], """(function(){var d=document.documentElement,c,g,soft=/bot\\b|crawl|spider|Google-InspectionTool|GoogleOther|bingpreview/i.test(navigator.userAgent);
if(!soft)try{c=document.createElement('canvas');g=c.getContext('webgl2',{alpha:true,depth:true,stencil:false,antialias:false,premultipliedAlpha:true,preserveDrawingBuffer:false,powerPreference:'high-performance',failIfMajorPerformanceCaveat:false});if(!g)soft=true;else{var e=g.getExtension('WEBGL_debug_renderer_info'),r=e?String(g.getParameter(e.UNMASKED_RENDERER_WEBGL)):'';
if(/swiftshader|llvmpipe|software|basic render/i.test(r))soft=true}}catch(err){soft=true}
if(/[?&]3d=1/.test(location.search))soft=false;
if(soft){var x=g&&g.getExtension('WEBGL_lose_context');x&&x.loseContext();window.__no3d=1;d.classList.add('no3d');document.addEventListener('DOMContentLoaded',function(){var a=document.querySelector('#p-way .pin'),b=document.getElementById('tickets');a&&b&&a.appendChild(b)});return}
/* this very canvas becomes the street; its model and its script start to load before the page is read to the end */
if(g)window.__tqCv=c;var u='img/hero-rt.9bd53ccb.glbz',p=fetch(u),s=document.createElement('script');p.catch(function(){});(window.__tqPre={})[u]=p;
window.__tqJs=new Promise(function(k){s.onload=s.onerror=k});s.src='js/lamplight.js?v=3';document.head.appendChild(s)})();
""", 'L1 L2 L3')
    r('<canvas id="world" aria-label="The Lamplight quarter: a night street you walk through by scrolling"></canvas>\n',
      '<canvas id="world" aria-label="The Lamplight quarter: a night street you walk through by scrolling"></canvas><script>(function(c,o){if(c){c.id=o.id;c.setAttribute("aria-label",o.getAttribute("aria-label"));o.parentNode.replaceChild(c,o)}})(window.__tqCv,document.getElementById("world"))</script>\n', 'L3 the canvas with the context')
    r('<script src="js/lamplight.js?v=2"></script>\n', '', 'L2 asked for in the head')
    r("if(window.BD3D)BD3D.renderCoins().then(l=>{if(l&&l.length)COINS=l}).catch(()=>{});\n", '', 'L2 coins')
    r('fontsOk.then(()=>{if(window.BDWorld&&!window.__no3d)boot()});', 'Promise.all([fontsOk,window.__tqJs]).then(()=>{if(window.BD3D)BD3D.renderCoins().then(l=>{if(l&&l.length)COINS=l}).catch(()=>{});if(window.BDWorld&&!window.__no3d)boot()});', 'L2 start')

    # ---- pictures of panels further down the walk give way to the street
    r('<img src="img/tk-players.f0750ea3.webp" alt=""', '<img src="img/tk-players.f0750ea3.webp" loading="lazy" fetchpriority="low" alt=""', 'L4 ticket 1')
    r('<img src="img/tk-partners.8f3022a2.webp" alt=""', '<img src="img/tk-partners.8f3022a2.webp" loading="lazy" fetchpriority="low" alt=""', 'L4 ticket 2')
    r('<img src="${IMG[f.hero]}" alt="">', '<img loading="lazy" fetchpriority="low" src="${IMG[f.hero]}" alt="">', 'L4 tabs')

    # ---- the foil of the tickets is painted when the street is on screen, or at the kiosk at the latest; never without 3D, where it is not shown
    r("if(faceImg.complete&&faceImg.naturalWidth)paint();else faceImg.addEventListener('load',paint);", "later.push(()=>{if(faceImg.complete&&faceImg.naturalWidth)paint();else faceImg.addEventListener('load',paint)});", 'P2 foil')
    r("const tickets=$$('.ticket');", "const tickets=$$('.ticket');let later=[];const paintNow=()=>{const l=later;later=[];if(!window.__no3d)l.forEach(f=>f())},paintSoon=()=>{const n=()=>{const f=later.shift();if(f){f();soon(n)}},soon=f=>window.requestIdleCallback?requestIdleCallback(f,{timeout:1500}):setTimeout(f,60);soon(n)};", 'P2 foil queue')
    r("if(ldDone)return;ldDone=true;", "if(ldDone)return;ldDone=true;paintSoon();", 'P2 after the loader')
    r("if(id==='kiosk')startTickets();", "if(id==='kiosk'){paintNow();startTickets()}", 'P2 at the kiosk')

    r("if(u>kq.t0-1.3&&u<kq.t1+1.3){world.projectQuads(tickets)", "if(u>kq.t0-1.3&&u<kq.t1+1.3){if(later.length)paintNow();world.projectQuads(tickets)", 'P2 on the way to the kiosk')

    # ---- loops nobody sees
    r(".tap.on{opacity:1}", ".tap.on{opacity:1}.tap.zz i,.hint.zz b:after{animation-play-state:paused}", 'P1 css')
    r('<div class="tap" id="tapLever"', '<div class="tap zz" id="tapLever"', 'P1 lever ring')
    r('<div class="tap" id="tapSpin"', '<div class="tap zz" id="tapSpin"', 'P1 spin ring')
    r("const place=(el,p,dx)=>{if(!p||p[0]<0||p[1]<0||p[0]>innerWidth||p[1]>innerHeight){el.classList.remove('on');return}el.style.transform=`translate3d(${p[0]+dx}px,${p[1]-9}px,0)`;el.classList.add('on')};",
      "const show=(el,v)=>{if(el._on===v)return;el._on=v;el.classList.toggle('on',v);clearTimeout(el._z);if(v)el.classList.remove('zz');else el._z=setTimeout(()=>el.classList.add('zz'),450)};\n"
      "  const place=(el,p,dx)=>{if(!p||p[0]<0||p[1]<0||p[0]>innerWidth||p[1]>innerHeight){show(el,false);return}el.style.transform=`translate3d(${p[0]+dx}px,${p[1]-9}px,0)`;show(el,true)};", 'P1 rings')
    r("else if(tapL.classList.contains('on')||tapS.classList.contains('on')){tapL.classList.remove('on');tapS.classList.remove('on')}", "else{show(tapL,false);show(tapS,false)}", 'P1 rings off')
    r("document.body.classList.toggle('at-home',id==='hero');", "document.body.classList.toggle('at-home',id==='hero');clearTimeout(hintZ);if(id==='hero')hintEl.classList.remove('zz');else hintZ=setTimeout(()=>hintEl.classList.add('zz'),550);", 'P1 hint')
    r("function onStation(id,dnaIdx){", "const hintEl=$('.hint');let hintZ=0;\nfunction onStation(id,dnaIdx){", 'P1 hint element')
    r("background:rgba(10,1,5,.72);backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);opacity:0;visibility:hidden;transition:opacity .35s,visibility .35s}", "background:rgba(10,1,5,.72);opacity:0;visibility:hidden;transition:opacity .35s,visibility .35s}\n.gm.on,.gm.bf{backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px)}", 'P1 closed window has no blur')
    r("gm.classList.remove('on');if(lenis)lenis.start()}", "gm.classList.add('bf');gm.classList.remove('on');setTimeout(()=>gm.classList.remove('bf'),400);if(lenis)lenis.start()}", 'P1 blur leaves after the fade')
    f.save()


if __name__ == '__main__':
    script(); page()
    print('ok')

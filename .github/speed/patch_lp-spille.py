#!/usr/bin/env python3
"""Speed patches for Spillehallen, lp/site/spille/ (run once on a clean main, from the repo root).
Needs node and meshoptimizer (1.x) for the model step: MESHOPT_DIR=/path/to/node_modules/meshoptimizer

Nothing here changes what is drawn. What was wrong, by size of the waste, and what each patch does:

AT REST
  R1 the whole scene (97 draws, every pixel of the screen) was drawn 60 times a second at any depth of the page, although
     after the camera stops only one thing moves: the pulse of the green button on the machine. Every number the picture
     depends on is now remembered; if none changed, nothing is drawn. If only the button's light changed, only the
     rectangle around the button and its glow is drawn again (scissor; the objects outside it are skipped). The rest of
     the canvas stays as it is, for that the context keeps its buffer (preserveDrawingBuffer).
  R2 where the button is outside the screen and nothing moves, the frame loop stops. It starts again on scroll, on a
     change of layout or size, on a pointer over the canvas, on a tap, when a texture arrives, when the tab comes back.
  R3 the camera approaches its place for ever (a fraction of the rest in every frame). It is put there when less than
     0.00001 is left: 0.02 of a pixel.
EVERY FULL FRAME (scroll, reels, drag)
  F1 parts that look the same (17 chrome, 4 black lacquer, 5 lamp sockets, ...) each had a material of its own, so the
     page's own merging step never joined them. Now one mesh per look: 97 draws -> 54 together with F2. The grill stays
     apart (its pattern follows the part's own coordinates), two parts that share a plane with others keep their place in the order, buttons, lamps, reels and glass too (they move or change).
  F2 the 16 glows are one mesh instead of 16 sprites: same positions, colours and blending.
  F4 only the camera moves on scroll, yet the position of every object was worked out again; now only when the machine is
     turned, a reel spins or a button is pressed.
  F3 the floor and the hall were drawn before the machine that covers them; now after it, so covered pixels are not shaded.
START
  S1 the shaders were started ahead, but the first frame waited for them on the main thread. Now the page waits for the
     driver without blocking and then reads the uniform tables one program at a time; the same for the environment map.
  S2 textures go to the graphics card one by one before the first frame, later ones (lobby, game screen, small screens)
     when they are ready and not inside a frame. The small screens were sent twice, the first time empty.
  S3 the nine pictures of the lobby screen were requested only after the model had arrived and had been parsed.
LOAD
  L1 the model carried texture coordinates for materials that have no texture; removed, everything else bit for bit.
     861 KB -> 699 KB, with the host's gzip 468 -> 403 KB.
PAGE
  D1 the arrow hint of the first screen keeps swaying while it is off screen; now it is paused there.

Every patch is an exact, unique string replacement; the script stops if an anchor is not found exactly once.
"""
import hashlib, os, subprocess, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(HERE, '..', '..', 'lp', 'site', 'spille')
MESHOPT = os.environ.get('MESHOPT_DIR', '/home/claude/work/node_modules/meshoptimizer')

REPACK = r'''// node repack.js <in.glb> <out.glb> <meshoptimizer dir> <materials that have a texture, json>
const fs=require('fs');const [,,IN,OUT,DIR,KEEP]=process.argv;const D=require(DIR+'/meshopt_decoder.cjs');let E;
const tex=new Set(JSON.parse(KEEP)); // materials with a texture: only these read texture coordinates
(async()=>{E=(await import(require('url').pathToFileURL(DIR+'/index.js'))).MeshoptEncoder;await D.ready;await E.ready;const b=fs.readFileSync(IN);const jl=b.readUInt32LE(12);const j=JSON.parse(b.slice(20,20+jl).toString());const bin=b.slice(20+jl+8);
 const raw=i=>{const e=j.bufferViews[i].extensions.EXT_meshopt_compression,src=new Uint8Array(bin.buffer,bin.byteOffset+(e.byteOffset||0),e.byteLength),t=new Uint8Array(e.count*e.byteStride);
  if(e.mode==='TRIANGLES')D.decodeIndexBuffer(t,e.count,e.byteStride,src);else D.decodeVertexBuffer(t,e.count,e.byteStride,src);return {e,t}}; // attributes stay in their stored (filtered) form: re-encoding is lossless
 const out=[],views=[],acc=[];let off=0,fb=0;const pad4=()=>{while(off%4){out.push(Buffer.alloc(1));off++}};
 for(const im of j.images||[]){const v=j.bufferViews[im.bufferView];pad4();const d=bin.slice(v.byteOffset||0,(v.byteOffset||0)+v.byteLength);views.push({buffer:0,byteOffset:off,byteLength:d.length});out.push(d);off+=d.length;im.bufferView=views.length-1}
 const put=(buf,e)=>{pad4();views.push({buffer:1,byteOffset:fb,byteLength:e.count*e.byteStride,...(e.mode==='ATTRIBUTES'?{byteStride:e.byteStride,target:34962}:{target:34963}),extensions:{EXT_meshopt_compression:{...e,byteOffset:off,byteLength:buf.length}}});out.push(Buffer.from(buf));off+=buf.length;fb+=e.count*e.byteStride;while(fb%4)fb++;return views.length-1};
 const iv=raw(j.accessors[j.meshes[0].primitives[0].indices].bufferView);const I16=new Uint16Array(iv.t.buffer);let v0=0,v1=0;const idx=[],fix=[];
 for(const m of j.meshes)for(const p of m.primitives){if(j.accessors[p.indices].bufferView!==j.accessors[j.meshes[0].primitives[0].indices].bufferView)throw 'index view';if(!tex.has(j.materials[p.material].name)){delete p.attributes.TEXCOORD_0;delete p.attributes.TANGENT}
   const names=Object.keys(p.attributes).sort();const src=names.map(n=>{const a=j.accessors[p.attributes[n]];if((a.byteOffset||0)!==0)throw 'offset';return {a,n,...raw(a.bufferView)}});const cnt=src[0].a.count;
   const ia=j.accessors[p.indices];const ix=I16.subarray((ia.byteOffset||0)/2,(ia.byteOffset||0)/2+ia.count);
   const map=new Map,re=new Int32Array(cnt).fill(-1),keep=[];const ni=new Uint16Array(ia.count);
   for(let k=0;k<ix.length;k++){const v=ix[k];if(re[v]<0){let key='';for(const s of src)key+=Buffer.from(s.t.buffer,v*s.e.byteStride,s.e.byteStride).toString('latin1');let q=map.get(key);if(q===undefined){q=keep.length;map.set(key,q);keep.push(v)}re[v]=q}ni[k]=re[v]}
   v0+=cnt;v1+=keep.length;
   for(const s of src){const st=s.e.byteStride,t=new Uint8Array(keep.length*st);keep.forEach((v,k)=>t.set(s.t.subarray(v*st,v*st+st),k*st));const e={buffer:0,byteStride:st,count:keep.length,mode:'ATTRIBUTES',...(s.e.filter?{filter:s.e.filter}:{})};
     const vb=put(E.encodeVertexBufferLevel(t,keep.length,st,2,0),e);acc.push({...s.a,bufferView:vb,count:keep.length});p.attributes[s.n]=acc.length-1}
   idx.push(ni);fix.push([p,ia])}
 let n=0;for(const x of idx)n+=x.length;const all=new Uint16Array(n);n=0;idx.forEach((x,k)=>{all.set(x,n);acc.push({...fix[k][1],byteOffset:n*2,bufferView:-1});fix[k][0].indices=acc.length-1;n+=x.length});
 const vi=put(E.encodeIndexBuffer(new Uint8Array(all.buffer),n,2),{buffer:0,byteStride:2,count:n,mode:'TRIANGLES'});for(const a of acc)if(a.bufferView===-1)a.bufferView=vi;
 j.accessors=acc;j.bufferViews=views;const body=Buffer.concat(out);const pad=Buffer.alloc((4-body.length%4)%4);const BIN=Buffer.concat([body,pad]);
 j.buffers=[{byteLength:body.length},{byteLength:fb,extensions:{EXT_meshopt_compression:{fallback:true}}}];let js=Buffer.from(JSON.stringify(j));js=Buffer.concat([js,Buffer.alloc((4-js.length%4)%4,32)]);
 const h=Buffer.alloc(20);h.write('glTF',0);h.writeUInt32LE(2,4);h.writeUInt32LE(12+8+js.length+8+BIN.length,8);h.writeUInt32LE(js.length,12);h.write('JSON',16);const h2=Buffer.alloc(8);h2.writeUInt32LE(BIN.length,0);h2.write('BIN\0',4);
 fs.writeFileSync(OUT,Buffer.concat([h,js,h2,BIN]));console.log('vertices',v0,'->',v1,'bytes',b.length,'->',fs.statSync(OUT).size)})().catch(e=>{console.error(e);process.exit(1)});'''

LIB = r'''/* what is drawn and when */
var tqOn=1,tqZ=0,tqD=1,tqN=0,tqS=[],tqA=null,tqV=-1,tqT=[],tqL=null,tqTop=null,
/* a value the picture depends on: if it changed, the next frame is drawn in full */
tqC=v=>{let c=tqS[tqN]!==v;c&&(tqS[tqN]=v,tqD=1);tqN++;return c},
/* the frame loop sleeps while nothing moves; this starts it again */
tqW=()=>{tqOn||(tqOn=tqZ=1,requestAnimationFrame(Ch))},
/* a message, because chained timers are clamped to 4 ms */
tqMc=new MessageChannel,tqMq=[],tqTick=()=>new Promise(r=>{tqMq.push(r);tqMc.port2.postMessage(0)});tqMc.port1.onmessage=()=>tqMq.shift()();
/* wait for the driver without holding the page, then read the uniform tables one program at a time, so that no frame waits for a shader */
var tqWarm=async()=>{let P=()=>[...qt.info.programs];for(;P().some(p=>!p.isReady());)await new Promise(r=>setTimeout(r,6));for(let p of P())await tqTick(),p.getUniforms(),p.getAttributes()};
/* the environment map's own three shaders, with a target of the kind it draws to */
var tqEnv=async()=>{Cx._setSize(256);Cx._allocateTargets();let t=new Bn(1,1,{type:wr,format:Kt,colorSpace:Pt,depthBuffer:!1}),b=new Ct({name:"PMREM.Background",side:kt,depthWrite:!1,depthTest:!1}),c=new bt;qt.setRenderTarget(t);for(let o of [new nt(new Pi,b),Ph,new nt(Cx._lodPlanes[0],Cx._blurMaterial)])qt.compile(o,c);qt.setRenderTarget(null);await tqWarm();return()=>{b.dispose();t.dispose()}};
/* textures one at a time */
var tqTex=async()=>{let s=new Set;mn.traverse(o=>{let m=o.material;if(m)for(let k of ["map","emissiveMap","alphaMap"])m[k]&&s.add(m[k])});for(let t of s)await tqTick(),t.version>0&&qt.initTexture(t)};
/* parts that look the same get the same key. No light of their own, no texture, not see-through; the grill's pattern follows its own coordinates, so it is left out; the inner bezel and the ticket lip touch other parts face to face and must stay after them */
var tqSame=o=>{let m=o.material,g=m.isMeshStandardMaterial&&!m.isMeshPhysicalMaterial&&m.name!=="grill"&&!["reelbezel_in","ticketlip"].includes(o.name)&&!m.transparent;if(!g||m.map||m.emissiveMap)return m.uuid+"|"+Object.keys(o.geometry.attributes).sort();if(m.emissive.r+m.emissive.g+m.emissive.b>0)return m.uuid;return[m.name==="paint",m.color.r,m.color.g,m.color.b,m.metalness,m.roughness,m.envMapIntensity,m.fog,m.side].join()};
/* the part's vertices in the machine's coordinates; full floats, so that turning a part does not round its compact normals again */
var tqFlat=(g,m,uv)=>{let r=new St;for(let k of uv?["position","normal","uv"]:["position","normal"]){let a=g.attributes[k],n=a.itemSize,o=new Float32Array(a.count*n);for(let i=0;i<a.count;i++)for(let c=0;c<n;c++)o[i*n+c]=a.getComponent(i,c);r.setAttribute(k,new gt(o,n))}g.index&&r.setIndex(g.index.clone());return r.applyMatrix4(m)};
'''

GLOW = r'''/* all glows in one draw: the sprite's own arithmetic, the centre in camera space is worked out here */
var tqGlow=(()=>{let n=_f.length,g=new St,P=new Float32Array(n*12),U=new Float32Array(n*8),I=[],q=new gt(new Float32Array(n*12),3),c=new gt(new Float32Array(n*16),4),v=new C;q.usage=c.usage=35048;
_f.forEach((h,i)=>{let s=h.sp.scale.x*.5;[[-1,-1],[1,-1],[1,1],[-1,1]].forEach(([x,y],k)=>{P.set([x*s,y*s,0],i*12+k*3);U.set([x*.5+.5,y*.5+.5],i*8+k*2)});let b=i*4;I.push(b,b+1,b+2,b,b+2,b+3)});
g.setAttribute("position",new gt(P,3));g.setAttribute("uv",new gt(U,2));g.setAttribute("tqM",q);g.setAttribute("tqK",c);g.setIndex(I);
let m=new nt(g,new $t({uniforms:{map:{value:Wx}},blending:rr,depthWrite:!1,transparent:!0,toneMapped:!1,
vertexShader:"attribute vec3 tqM; attribute vec4 tqK; varying vec2 vT; flat varying vec4 vK; void main(){ vT = uv; vK = tqK; vec4 mvPosition = vec4( tqM, 1.0 ); mvPosition.xy += position.xy; gl_Position = projectionMatrix * mvPosition; }",
fragmentShader:"uniform sampler2D map; varying vec2 vT; flat varying vec4 vK;\nvoid main(){ vec4 diffuseColor = vK; diffuseColor *= texture2D( map, vT ); vec3 outgoingLight = diffuseColor.rgb;\n#include <opaque_fragment>\n#include <colorspace_fragment>\n}"}));
m.frustumCulled=!1;m.renderOrder=3;Bi.add(m);
return()=>{rn.updateMatrixWorld();Bi.updateWorldMatrix(!1,!1);_f.forEach((h,i)=>{v.copy(h.sp.position).applyMatrix4(Bi.matrixWorld).applyMatrix4(rn.matrixWorldInverse);let {color:k,opacity:a}=h.sp.material;for(let j=0;j<4;j++)q.array.set([v.x,v.y,v.z],i*12+j*3),c.array.set([k.r,k.g,k.b,a],i*16+j*4)});q.needsUpdate=c.needsUpdate=!0}})();
/* only what gives light changes its strength */
Mo=Mo.filter(({m:{emissive:e}})=>e.r+e.g+e.b>0);tqL=_o&&_o.material;
/* covered pixels of the floor and the hall are not worth shading: the machine first */
Lh.renderOrder=1;Sh.children.forEach(h=>{h.renderOrder=1});
/* where two parts share a plane the later one is seen: the same order as before (lacquer, chrome, then what lies on the chrome) */
for(let [n,o] of [["merged_chrome",.1],["merged_inner",.2],["reelbezel_in",.2],["ticketlip",.3]])Lt.getObjectByName(n).renderOrder=o;
/* the rectangle, in real pixels, that the pulsing button and its glow can touch; the objects that reach into it get the second layer */
var tqArea=()=>{if(!tqL)return{w:0};let W=Mn.width,H=Mn.height,a=[1e9,1e9,-1e9,-1e9],near=0,v=new C,V=rn.matrixWorldInverse,put=()=>{v.z>-.31&&(near=1);v.applyMatrix4(rn.projectionMatrix);a=[Math.min(a[0],v.x),Math.min(a[1],v.y),Math.max(a[2],v.x),Math.max(a[3],v.y)]},g=_o.geometry;g.boundingBox||g.computeBoundingBox();
let b=[g.boundingBox.min,g.boundingBox.max];for(let k=0;k<8;k++)v.set(b[k&1].x,b[k>>1&1].y,b[k>>2].z).applyMatrix4(_o.matrixWorld).applyMatrix4(V),put();
for(let h of _f)if(h.m===tqL)for(let k=0;k<4;k++)v.copy(h.sp.position).applyMatrix4(Bi.matrixWorld).applyMatrix4(V),v.x+=((k&1)-.5)*h.sp.scale.x,v.y+=((k>>1)-.5)*h.sp.scale.x,put();
near&&(a=[-1,-1,1,1]);let x=Math.max(0,Math.floor((a[0]*.5+.5)*W)-2),y=Math.max(0,Math.floor((a[1]*.5+.5)*H)-2),X=Math.min(W,Math.ceil((a[2]*.5+.5)*W)+2),Y=Math.min(H,Math.ceil((a[3]*.5+.5)*H)+2);if(X<=x||Y<=y)return{w:0};
let F=new hr().setFromProjectionMatrix(new Le().set(W/(X-x),0,0,(W-X-x)/(X-x),0,H/(Y-y),0,(H-Y-y)/(Y-y),0,0,1,0,0,0,0,1).multiply(rn.projectionMatrix).multiply(V));
mn.traverse(h=>{(h.isMesh||h.isLight)&&(h.layers.mask=h.isLight||!h.frustumCulled||F.intersectsObject(h)?3:1)});return{x,y,w:X-x,h:Y-y}};
var tqPart=({x,y,w,h})=>{let p=qt.getPixelRatio();qt.setScissor(x/p,y/p,w/p,h/p);qt.setScissorTest(!0);rn.layers.mask=2;qt.render(mn,rn);rn.layers.mask=1;qt.setScissorTest(!1)};
'''


class Page:
    def __init__(self):
        self.path = os.path.join(SITE, 'index.html')
        self.s = open(self.path, encoding='utf-8').read()

    def rep(self, old, new, tag):
        n = self.s.count(old)
        assert n == 1, f'{tag}: anchor found {n} times: {old[:90]}'
        self.s = self.s.replace(old, new)


def repack(url):
    """drop unused vertex attributes, keep everything else bit for bit; new content, new name"""
    src = os.path.join(SITE, url)
    with tempfile.TemporaryDirectory() as d:
        js, out = os.path.join(d, 'r.js'), os.path.join(d, 'o.glb')
        open(js, 'w').write(REPACK)
        subprocess.run(['node', js, src, out, MESHOPT, '["screen","led","reel0","reel1","reel2"]'], check=True)
        data = open(out, 'rb').read()
    new = 'x/' + hashlib.sha1(data).hexdigest()[:12] + '.glb'
    open(os.path.join(SITE, new), 'wb').write(data)
    os.remove(src)
    return new


def main():
    p = Page(); r = p.rep

    # ---- load
    glb = repack('x/08e5ed735e5a.glb')
    lobby = ['7379cf64adef', '0f3e562415a7', 'ea97c900a232', 'd0266c783569', '0a450fa25844', 'a579ab8e7edc', '6ad1185fda23', 'da9d0aeb8dad', '127c20cc5bde']
    r('<link rel="preload" as="fetch" crossorigin href="x/08e5ed735e5a.glb">',
      f'<link rel="preload" as="fetch" crossorigin href="{glb}">' + ''.join(f'<link rel="preload" as="image" fetchpriority="low" href="x/{k}.webp">' for k in lobby), 'L1 S3 preload')
    r('"glb": "x/08e5ed735e5a.glb"', f'"glb": "{glb}"', 'L1 model')

    # ---- library
    r('var Xn=window.__A;window.__dbg={};', 'var Xn=window.__A;window.__dbg={};' + LIB, 'library')

    # ---- start
    r('antialias:!0,powerPreference:"high-performance"});qt.toneMapping=Rl;', 'antialias:!0,powerPreference:"high-performance",preserveDrawingBuffer:!0});qt.debug.checkShaderErrors=!1;qt.toneMapping=Rl;', 'R1 keep the buffer')
    r('var Cx=new Ss(qt);mn.environment=Cx.fromScene(Ph,.025).texture;', 'var Cx=new Ss(qt),tqEd=await tqEnv();mn.environment=Cx.fromScene(Ph,.025).texture;tqEd();', 'S1 environment shaders')
    r('t.onload=()=>e(t),t.src=i})', 't.onload=()=>{let n=()=>e(t);t.decode?t.decode().then(n,n):n()},t.src=i})', 'S2 decode before use')
    r('var Ih=new Ts(yo);Ih.colorSpace=ht;', 'var Ih=new Ts(yo);Ih.colorSpace=ht;Ih.version=0;tqT.push(Ih);', 'S2 no empty upload')
    r('Ih.needsUpdate=!0})();', 'Ih.needsUpdate=!0,qt.initTexture(Ih),tqW()})();', 'S2 small screens')
    r('Fx().then(i=>{Dh=i,vo||(Et.emissiveMap=i,Et.needsUpdate=!0)})', 'Fx().then(i=>{qt.initTexture(i),tqW(),Dh=i,vo||(Et.emissiveMap=i,Et.needsUpdate=!0)})', 'S2 lobby')
    r('.then(t=>{e===i&&(Fs=t)})', '.then(t=>{e===i&&(t&&qt.initTexture(t),Fs=t)})', 'S2 game screen')
    r('let i=Nx.load(Xn.shadow),e=new nt(', 'let i=Nx.load(Xn.shadow,h=>{qt.initTexture(h);tqW()});tqT.push(i);let e=new nt(', 'R2 shadow texture arrives')
    r('requestAnimationFrame(Ch);document.documentElement.classList.add("ready")', 'tqWarm().then(tqTex).then(()=>requestAnimationFrame(Ch));document.documentElement.classList.add("ready")', 'S1 first frame')

    # ---- fewer draws
    r('o.position.set(0,n,s),Lt.add(o);', 'o.position.set(0,n,s),Lt.add(o),tqTop=o;', 'F1 the sign on top')
    r('||n.parent!==Lt)return;let s=n.geometry,r=n.material.uuid+"|"+Object.keys(s.attributes).sort().join(",")+"|"+!!s.index;', '||n.parent!==Lt&&n.parent!==tqTop)return;let s=n.geometry,r=tqSame(n)+"|"+!!s.index;', 'F1 same look')
    r('let s=n.map(o=>o.geometry.clone().applyMatrix4(new Le().multiplyMatrices(i,o.matrixWorld))),r=Vl(s);', 'let s=n.map(o=>tqFlat(o.geometry,new Le().multiplyMatrices(i,o.matrixWorld),o.material.map||o.material.emissiveMap)),r=Vl(s);', 'F1 merge')
    r('n.renderOrder=3,Bi.add(n),_f.push({sp:n,', 'n.renderOrder=3,_f.push({sp:n,', 'F2 no sprites')
    r('var Xx={hero:{t:[0,1.3,.05]', GLOW + 'var Xx={hero:{t:[0,1.3,.05]', 'F2 F3 R1 one glow, rectangle')

    # ---- the frame
    r('t=Math.min(Kx.getDelta(),.05),n=performance.now()/1e3;', 't=Kx.getDelta(),n=performance.now()/1e3;t=tqZ?1/60:Math.min(t,.05);tqZ=0;', 'R2 first step after sleep')
    r('for(let h in s)lt[h]=sn(lt[h],s[h],r);yn||(po+=Nr,Nr*=.93,Math.abs(Nr)<4e-4&&(po*=1-t*.35)),', 'let tqQ=!yn;for(let h in s)lt[h]=sn(lt[h],s[h],r),Math.abs(lt[h]-s[h])<1e-5?lt[h]=s[h]:tqQ=!1;yn||(po+=Nr,Nr*=.93,Math.abs(Nr)<4e-4&&(po*=1-t*.35),Math.abs(Nr)<1e-6&&(Nr=0,Math.abs(po)<3e-5&&(po=0))),', 'R3 arrive')
    r('for(let h=mo.length-1;h>=0;h--){', 'let tqM=mo.length>0;tqM&&(tqD=1);for(let h=mo.length-1;h>=0;h--){', 'R1 pressed buttons')
    r('let l=performance.now();qt.render(mn,rn),Rh+=performance.now()-l,Th+=performance.now()-e,bo++,requestAnimationFrame(Ch)}',
      'tqN=0;for(let h in lt)tqC(lt[h]);tqM=tqC(po)||tqM;tqC(Nh.value);for(let h of Mo)h.m!==tqL&&tqC(h.m.emissiveIntensity);for(let h of ki)tqM=tqC(h.o.rotation.x)||tqM;mn.matrixWorldAutoUpdate=tqM;Et&&(tqC(Et.emissiveIntensity),tqC(Et.emissiveMap));for(let h of tqT)tqC(h.version);'
      'let l=performance.now(),u=tqL?tqL.emissiveIntensity:0,d=tqD;if(d)tqGlow(),qt.render(mn,rn),tqD=0,tqA=null,tqV=u;else{tqA=tqA||tqArea();u!==tqV&&(tqA.w&&(tqGlow(),tqPart(tqA)),tqV=u)}'
      'Rh+=performance.now()-l,Th+=performance.now()-e,bo++;'
      'd||!tqQ||Nr||po||mo.length||fi>0||Dr.busy||!(af||Ir)||o<2.1||tqA.w||ki.some(h=>h.t0!==void 0)?requestAnimationFrame(Ch):tqOn=0}', 'R1 R2 draw what changed')

    # ---- what wakes the loop
    r('Ur={clientX:i.clientX,clientY:i.clientY}});', 'Ur={clientX:i.clientX,clientY:i.clientY},tqW()});', 'R2 hover')
    r('yn={x:i.clientX,y:i.clientY,sx:i.clientX,t:performance.now(),moved:0},Nr=0});', 'yn={x:i.clientX,y:i.clientY,sx:i.clientX,t:performance.now(),moved:0},Nr=0,tqW()});', 'R2 press')
    r('function yf(i){let e=i.userData.kind;', 'function yf(i){tqW();let e=i.userData.kind;', 'R2 tap')
    r('function Or(){if(Dr.busy)return;', 'function Or(){if(Dr.busy)return;tqW();', 'R2 spin')
    r('function Mf(i){if(!Et)return;', 'function Mf(i){if(!Et)return;tqW();', 'R2 another game')
    r('qt.setSize(mi,gi,!1),rn.aspect=mi/gi,', 'qt.setSize(mi,gi,!1),tqD=1,rn.aspect=mi/gi,', 'R1 new size')
    r('Math.min(t.height,innerHeight)*.5)})}function xf(){', 'Math.min(t.height,innerHeight)*.5)}),tqW()}function xf(){', 'R2 layout')
    r('addEventListener("resize",()=>Oh(!1));', 'addEventListener("resize",()=>Oh(!1));addEventListener("scroll",tqW,{passive:!0});{let i=()=>{document.hidden||(tqD=1,tqW())};document.addEventListener("visibilitychange",i);addEventListener("pageshow",i);Mn.addEventListener("webglcontextrestored",i)}'
      '{let i=Br(".turn");i&&new IntersectionObserver(e=>{i.style.animationPlayState=e[e.length-1].isIntersecting?"":"paused"}).observe(i)}', 'R2 D1 scroll, tab, hint')

    open(p.path, 'w', encoding='utf-8').write(p.s)


if __name__ == '__main__':
    main()

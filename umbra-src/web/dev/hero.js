import {Engine,T,S} from '../src/engine.js'; import {Shoe} from '../src/shoe.js'; import {Hero} from '../src/hero.js';
const q=new URLSearchParams(location.search),W=+q.get('w')||1512,H=+q.get('h')||827,D=+q.get('d')||1; const E=new Engine(document.querySelector('canvas'),{keep:true,envSize:256}); E.size(W,H,D);
const I=(n,f,o)=>E.image(n,'/tex/'+f,o); await Promise.all([I('foam','foam.avif'),I('cell','cell.avif'),I('rubber','rubber.avif'),I('carbon','carbon.avif'),I('mesh','mesh.avif'),I('knit','knit.avif'),I('lace','lace.avif'),I('zone','zone.webp',{nomip:true,noflip:true})]);
const un=async f=>new Uint8Array(await new Response((await fetch(f)).body.pipeThrough(new DecompressionStream('gzip'))).arrayBuffer());
const shoe=new Shoe(E,await E.pack(await un('/out/shoe.bin'))), lg=await E.pack(await un('/out/letters.bin')); const h=new Hero(E,shoe,lg); h.scene.add(shoe.g); h.fit(W,H);
h.pose(+q.get('phi')||0); if(q.get('yaw')){h.yaw=+q.get('yaw');h.pose(+q.get('phi')||0)} h.settle(); h.light(); h.shadows();
const r=E.r; r.setClearColor(0,0); const o=E.rt(E.W,E.H,{samples:4}); r.setRenderTarget(o); r.clear(); r.render(h.scene,h.cam);
const m=E.rt(E.W>>1,E.H>>1); const R=new T.Matrix4().makeScale(1,1,-1); h.scene.matrixAutoUpdate=false; h.scene.matrix.copy(R); h.scene.matrixWorldNeedsUpdate=true; h.scene.updateMatrixWorld(true); r.setRenderTarget(m); r.clear(); r.render(h.scene,h.cam); h.scene.matrix.identity(); h.scene.updateMatrixWorld(true);
const u=h.mat.uniforms; u.tO.value=o.texture; u.tR.value=m.texture; u.uInv.value.multiplyMatrices(h.cam.matrixWorld,h.cam.projectionMatrixInverse); u.uExp.value=1.05; E.pass(h.mat,null,[0,0,E.W,E.H]); r.getContext().finish(); console.log('tri',r.info.render.triangles); window.READY=1;

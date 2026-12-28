import * as THREE from 'three'; import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js'; import {MeshoptDecoder} from 'three/addons/libs/meshopt_decoder.module.js'; import {EXRLoader} from 'three/addons/loaders/EXRLoader.js';
import {initMetal,metal} from './metal.js';
const q=new URLSearchParams(location.search); const S=+(q.get('s')||700), ry=+(q.get('ry')||-28), rx=+(q.get('rx')||0), D=+(q.get('d')||7.2), spp=+(q.get('spp')||8);
const c=document.createElement('canvas'); document.body.appendChild(c); document.body.style.cssText='margin:0;background:#fff';
const r=new THREE.WebGLRenderer({canvas:c,antialias:true,alpha:true,preserveDrawingBuffer:true}); r.setSize(S,S,false); r.toneMapping=THREE.NoToneMapping; r.outputColorSpace=THREE.LinearSRGBColorSpace;
(async()=>{
  const exr=await new EXRLoader().loadAsync('/r/studio.exr'); exr.mapping=THREE.EquirectangularReflectionMapping; const pm=new THREE.PMREMGenerator(r); const rt=pm.fromEquirectangular(exr); const size=rt.width||rt.texture.image[0].width; console.log('pmrem',size);
  const bm=await createImageBitmap(await (await fetch('/r/micro.webp')).blob(),{premultiplyAlpha:'none',colorSpaceConversion:'none'}); const micro=new THREE.Texture(bm); micro.flipY=false; micro.wrapS=micro.wrapT=THREE.RepeatWrapping; micro.generateMipmaps=true; micro.minFilter=THREE.LinearMipmapLinearFilter; micro.anisotropy=8; micro.needsUpdate=true;
  const sh=initMetal(rt.texture,Math.log2(size)-3,micro);
  // equirect in three is Y-up; the studio is Z-up
  sh.uEnvRot.value.set(1,0,0, 0,0,1, 0,-1,0);
  const M={silver_sun:metal({finish:'sun',base:[.80,.83,.88],rough:.20,fan:.62,grain:.10,pitch:[210,0,0],smudge:.35,fans:13}),silver_pol:metal({base:[.86,.88,.91],rough:.08,smudge:.5}),blue_pol:metal({base:[.012,.058,.36],rough:.07,smudge:.35,inner:[.12,.16,.26]}),blue_edge:metal({base:[.012,.058,.36],rough:.13,smudge:.5,inner:[.12,.16,.26]})};
  const g=await new GLTFLoader().setMeshoptDecoder(MeshoptDecoder).loadAsync('/r/coin.opt.glb'); const root=g.scene; const BY={field:'silver_sun',rimf:'silver_pol',beads:'silver_pol',ring:'blue_edge',band:'silver_pol',caps:'blue_pol',porc:'blue_pol',stars:'blue_pol'}; root.traverse(o=>{if(o.isMesh){ let n=o.name; if(!BY[n]&&o.parent)n=o.parent.name; if(!BY[n])console.log('no material for',o.name); o.material=M[BY[n]||'silver_pol'];}});
  const sc=new THREE.Scene(); const piv=new THREE.Group(); piv.add(root); sc.add(piv); root.rotation.x=Math.PI/2; piv.rotation.z=THREE.MathUtils.degToRad(ry); piv.rotation.x=THREE.MathUtils.degToRad(rx);
  const cam=new THREE.PerspectiveCamera(2*Math.atan(18/95)*180/Math.PI,1,.1,50); cam.up.set(0,0,1); cam.position.set(0,-D,.5); cam.lookAt(0,0,0);
  // accumulate jittered frames in 2D for a clean still
  const c2=document.createElement('canvas'); c2.width=c2.height=S; const x=c2.getContext('2d'); const acc=new Float32Array(S*S*4);
  for(let i=0;i<spp;i++){ const jx=((i*.7548776662)%1)-.5, jy=((i*.5698402909)%1)-.5; cam.setViewOffset(S,S,jx,jy,S,S); sh.uFade.value=((i*.618)%1); r.render(sc,cam); x.globalCompositeOperation='copy'; x.drawImage(c,0,0); const d=x.getImageData(0,0,S,S).data; for(let k=0;k<d.length;k++)acc[k]+=d[k]; }
  const im=x.createImageData(S,S); for(let k=0;k<acc.length;k++)im.data[k]=acc[k]/spp; x.putImageData(im,0,0); c.replaceWith(c2); document.title='done'; console.log('done');
})().catch(e=>{console.error(e); document.title='err '+e.message});

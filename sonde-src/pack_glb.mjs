import { NodeIO } from '@gltf-transform/core'; import { ALL_EXTENSIONS } from '@gltf-transform/extensions'; import { weld, quantize, reorder, prune, dedup, meshopt, simplify } from '@gltf-transform/functions'; import { MeshoptEncoder, MeshoptDecoder, MeshoptSimplifier } from 'meshoptimizer'; import fs from 'fs';
await MeshoptEncoder.ready; await MeshoptDecoder.ready;
const io=new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({'meshopt.encoder':MeshoptEncoder,'meshopt.decoder':MeshoptDecoder});
for(const [src,dst] of JSON.parse(process.argv[2]||'[["s1","s1"],["s2","s2"]]')){
  const d=await io.read(`bl/${src}.glb`);
  // drop unused UV sets: a set that is all zeros carries nothing
  for(const m of d.getRoot().listMeshes())for(const p of m.listPrimitives())for(const s of ['TEXCOORD_0','TEXCOORD_1']){const a=p.getAttribute(s);if(!a)continue;const r=a.getArray();let z=true;for(let i=0;i<r.length;i++)if(Math.abs(r[i])>1e-6&&Math.abs(r[i]-1)>1e-6){z=false;break}if(z)p.setAttribute(s,null)}
  await d.transform(dedup(),weld(),prune({keepAttributes:true}),meshopt({encoder:MeshoptEncoder,level:'high',quantizePosition:15,quantizeNormal:10,quantizeTexcoord:14}));
  await io.write(`site/assets/${dst}.glb`,d);
  console.log(dst,(fs.statSync(`site/assets/${dst}.glb`).size/1024).toFixed(0)+' KB', d.getRoot().listNodes().map(n=>n.getName()).join(' '));
}

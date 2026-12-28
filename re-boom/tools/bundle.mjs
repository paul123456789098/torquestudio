// shared bundling: the physics binary is taken out of the library and packed as an asset of its own
import fs from 'fs';import zlib from 'zlib';import {build} from 'esbuild';
const physics={name:'physics',setup(b){b.onLoad({filter:/rapier3d-compat.*rapier\.mjs$/},a=>{let s=fs.readFileSync(a.path,'utf8');const m=s.match(/\w+\.toByteArray\("([A-Za-z0-9+/=]{100000,})"\)\.buffer/);if(!m)throw new Error('physics blob not found');
  const f='web/dist/physics.bin';if(!fs.existsSync(f)||process.env.REPACK)fs.writeFileSync(f,zlib.deflateRawSync(Buffer.from(m[1],'base64'),{level:9}));return{contents:s.replace(m[0],'globalThis.__physics()'),loader:'js'};});}};
export const bundle=(o={})=>build({entryPoints:['web/src/main.js'],bundle:true,format:'iife',target:'es2022',legalComments:'none',plugins:[physics],define:{'process.env.NODE_ENV':'"production"'},...o});
if(process.argv[1].endsWith('bundle.mjs'))await bundle({outfile:'web/site.js'});

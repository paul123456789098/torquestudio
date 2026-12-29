// one self-contained html: node build.mjs [out]
import {build} from 'esbuild';import fs from 'fs';import path from 'path';
const R=path.dirname(new URL(import.meta.url).pathname),out=process.argv[2]||R+'/build/vera.html',b64=f=>fs.readFileSync(R+'/'+f).toString('base64');
const min=!process.env.DEV,opt={bundle:true,write:false,minify:min,target:'es2022',legalComments:'none',logLevel:'error'};
const glsl={name:'glsl',setup(b){if(!min)return;b.onLoad({filter:/glsl\.js$|cloth\.js$/},a=>({contents:fs.readFileSync(a.path,'utf8').replace(/(`)([^`]*)(`)/g,(m,x,s,y)=>x+s.replace(/^\s*\/\/.*$/gm,'').replace(/[ \t]+\/\/ .*$/gm,'').replace(/[ \t]+/g,' ')+y)}))}};
const w=await build({...opt,entryPoints:[R+'/src/worker.js'],format:'iife',plugins:[glsl]});const wsrc=w.outputFiles[0].text;
const js=(await build({...opt,entryPoints:[R+'/src/main.js'],format:'esm',plugins:[{name:'w',setup(b){b.onResolve({filter:/^virtual:worker$/},()=>({path:'w',namespace:'w'}));b.onLoad({filter:/.*/,namespace:'w'},()=>({contents:'export default '+JSON.stringify(wsrc)}))}},glsl]})).outputFiles[0].text;
let css=fs.readFileSync(R+'/src/style.css','utf8');if(min)css=(await build({...opt,stdin:{contents:css,loader:'css'}})).outputFiles[0].text;
let h=fs.readFileSync(R+'/src/index.html','utf8');const mime={webp:'image/webp',svg:'image/svg+xml',jpg:'image/jpeg',png:'image/png',avif:'image/avif'};let miss=new Set;
const img=(m,f)=>{const p='assets/img/'+f;if(!fs.existsSync(R+'/'+p)){miss.add(f);return'data:image/gif;base64,R0lGODlhAQABAAAAACw='}return`data:${mime[f.split('.').pop()]};base64,${b64(p)}`};
css=css.replace(/img:([\w.-]+)/g,img);const jsi=js.replace(/img:([\w-]+\.(?:webp|svg|jpg|png|avif))/g,img);
const fonts=`@font-face{font-family:Season;src:url(data:font/woff2;base64,${b64('assets/fonts/SeasonSerif.woff2')}) format("woff2");font-display:block}@font-face{font-family:Archivo;font-weight:100 900;src:url(data:font/woff2;base64,${b64('node_modules/@fontsource-variable/archivo/files/archivo-latin-wght-normal.woff2')}) format("woff2");font-display:block}`;
const bins=fs.existsSync(R+'/src/bins.json')?JSON.parse(fs.readFileSync(R+'/src/bins.json')):[];
h=h.replace('/*FONTS*/',()=>fonts).replace('/*CSS*/',()=>css).replace(/img:([\w.-]+)/g,img);
const blobs=bins.map(n=>`<script type="text/plain" id="b-${n}">${b64('data/'+n+'.bin')}</script>`).join('\n');
h=h.replace('<script type="module">/*JS*/</script>',()=>blobs+'\n<script type="module">'+jsi.replace(/<\/script/g,'<\\/script')+'</script>');if(min)h=h.replace(/<!--(?!\[)[\s\S]*?-->\n?/g,'');
fs.mkdirSync(path.dirname(out),{recursive:true});fs.writeFileSync(out,h);console.log('built',out,(h.length/1e6).toFixed(2)+' MB','js',(js.length/1e3|0)+'k',miss.size?'missing '+[...miss]:'');

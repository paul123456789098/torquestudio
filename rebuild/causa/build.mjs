import {build} from 'esbuild'; import fs from 'fs'; import path from 'path';
const entry=process.argv[2]||'src/main.js', out=process.argv[3]||'dist/causa-prima.html';
const r=await build({entryPoints:[entry],bundle:true,minify:!process.env.DEV,format:'iife',write:false,target:'es2022',legalComments:'none',define:{'process.env.DEV':process.env.DEV?'true':'false'},loader:{'.glsl':'text'}});
const b64=f=>fs.readFileSync(f).toString('base64'); const mime={webp:'image/webp',jpg:'image/jpeg',png:'image/png',woff2:'font/woff2',bin:'application/octet-stream',svg:'image/svg+xml',avif:'image/avif'};
const uri=f=>`data:${mime[f.split('.').pop()]};base64,${b64(f)}`;
let css=fs.readFileSync('src/style.css','utf8'); for(const w of [300,400,500,600])css=css.replace(`%%F${w}%%`,uri(`assets/fonts/culture-${w}.woff2`));
let html=fs.readFileSync('src/index.html','utf8'); const logo=fs.readFileSync('src/logo.svg','utf8');
const icon='data:image/svg+xml;base64,'+Buffer.from('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 147 147"><g transform="translate(0 13)"><path fill="#ae8d3e" d="M85.33 83.29H61.47L25.65 119h95.5z"/><path fill="#d96f35" d="M146.6 72.95H0v10.49h146.6z"/><path fill="#abcefe" fill-rule="evenodd" d="M99.03 10.65a36.4 36.4 0 1 1-51.32 51.41 36.4 36.4 0 0 1 51.32-51.41ZM73.77 16.07 53.31 36.57l20.46 20.49 20.46-20.49z"/></g></svg>').toString('base64');
const js=r.outputFiles[0].text.replace(/<\/script/g,'<\\/script');
// binary payload: assets.json lists name->file; embedded as non-executed script tags
let pay=''; if(fs.existsSync('assets/list.json'))for(const [n,f] of Object.entries(JSON.parse(fs.readFileSync('assets/list.json')))){pay+=`<script type="application/octet-stream" id="a-${n}" data-t="${mime[f.split('.').pop()]}">${b64(f)}</script>\n`}
html=html.replaceAll('%%LOGO%%',()=>logo).replace('%%ICON%%',icon).replace('%%CSS%%',()=>css).replace('<script>%%JS%%</script>',()=>pay+'<script>'+js+'</script>');
html=html.replace(/%%IMG:([^%]+)%%/g,(_,f)=>fs.existsSync('assets/'+f)?uri('assets/'+f):'data:,');
fs.mkdirSync(path.dirname(out),{recursive:true}); fs.writeFileSync(out,html); console.log(out,(html.length/1048576).toFixed(2)+' MB');

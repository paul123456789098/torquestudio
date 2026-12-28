// one file with everything inside: fonts, geometry, textures, code
import * as esbuild from 'esbuild'; import fs from 'fs';
const b64=f=>fs.readFileSync(f).toString('base64');
const T=process.argv.includes('test');
const js=(await esbuild.build({entryPoints:['src/main.js'],bundle:true,format:'iife',minify:true,write:false,target:'es2022',loader:{'.json':'json'},legalComments:'none',...(T?{define:{UG_DEBUG:'1'}}:{}),logLevel:'warning'})).outputFiles[0].text;
let css=fs.readFileSync('src/style.css','utf8').replace('FONT_SPORT','data:font/woff2;base64,'+b64('assets/sport.woff2')).replace('FONT_HANKEN','data:font/woff2;base64,'+b64('assets/hanken.woff2')); css=(await esbuild.transform(css,{loader:'css',minify:true})).code;
const first=['geo.bin','label1.webp','lid_n.webp','leaf_a.webp','leaf_n.webp']; const all=fs.readdirSync('assets').filter(f=>/\.(webp|avif|bin)$/.test(f)&&f!=='poster.webp'); const list=[...first,...all.filter(f=>!first.includes(f))];
const data=list.map(f=>`<script type="text/plain" id="a:${f}">${b64('assets/'+f)}</script>`).join('\n');
let h=fs.readFileSync('src/index.html','utf8').replace('/*CSS*/',()=>css).replace('POSTER',()=>'data:image/webp;base64,'+b64('assets/poster.webp')).replace('<!--JS-->',()=>`<script type="text/plain" id="a:index">1</script>\n${data}\n<script>${js.replace(/<\/script/g,'<\\/script')}</script>`);
fs.mkdirSync('build',{recursive:true}); if(T) h=h.replace('</title>','</title><meta name="claude:search" content="A test copy of a concept page for a botanical soda. It scrolls by itself once and shows how fast each part draws.">').replace('</body>',()=>'<script>'+fs.readFileSync('tools/perf.js','utf8')+'</script></body>');
fs.writeFileSync(T?'build/undergrove-test.html':'build/undergrove.html',h); console.log((h.length/1048576).toFixed(2)+' MB', list.length+' assets');

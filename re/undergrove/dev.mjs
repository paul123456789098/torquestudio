// development build: bundle to dev/, serve with any static server
import * as esbuild from 'esbuild'; import fs from 'fs';
fs.mkdirSync('dev/assets',{recursive:true});
await esbuild.build({entryPoints:['src/main.js'],bundle:true,format:'iife',outfile:'dev/main.js',loader:{'.json':'json','.glsl':'text'},sourcemap:false,logLevel:'warning'});
let css=fs.readFileSync('src/style.css','utf8').replace('FONT_SPORT','assets/sport.woff2').replace('FONT_HANKEN','assets/hanken.woff2');
let h=fs.readFileSync('src/index.html','utf8').replace('/*CSS*/',()=>css).replace('<!--JS-->','<script src="main.js"></script>'); h=h.replace('POSTER','assets/poster.webp'); fs.writeFileSync('dev/index.html',h);
for(const f of fs.readdirSync('assets')) fs.copyFileSync('assets/'+f,'dev/assets/'+f);

import * as esbuild from 'esbuild';await esbuild.build({entryPoints:['src/lab.js'],bundle:true,format:'iife',outfile:'test/lab.js',target:'es2022',logLevel:'warning'});

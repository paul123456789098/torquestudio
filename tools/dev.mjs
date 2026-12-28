// tiny dev server: bundles src on demand, serves /r from the work folder
import http from 'http'; import fs from 'fs'; import path from 'path'; import * as esbuild from 'esbuild';
const ROOT=path.resolve(import.meta.dirname,'..'), SRC=ROOT+'/src', R=ROOT+'/bin'; const T={'.js':'text/javascript','.html':'text/html','.png':'image/png','.webp':'image/webp','.jpg':'image/jpeg','.woff2':'font/woff2'};
http.createServer(async(q,s)=>{ const u=new URL(q.url,'http://x'); try{
  if(u.pathname.startsWith('/t/')){ s.setHeader('content-type','text/html'); s.end(`<!doctype html><meta charset=utf-8><body><script src="/b/${u.pathname.slice(3)}.js"></script>`); return; }
  if(u.pathname.startsWith('/b/')){ const o=await esbuild.build({entryPoints:[SRC+'/'+u.pathname.slice(3)],bundle:true,write:false,format:'iife',nodePaths:[ROOT+'/tools/node_modules'],loader:{'.glsl':'text','.json':'json'},logLevel:'silent'}); s.setHeader('content-type','text/javascript'); s.end(o.outputFiles[0].text); return; }
  const f=u.pathname.startsWith('/r/')?R+u.pathname.slice(2):u.pathname.startsWith('/d/')?ROOT+'/dist/'+u.pathname.slice(3):SRC+u.pathname; s.setHeader('content-type',T[path.extname(f)]||'application/octet-stream'); s.end(fs.readFileSync(f)); }catch(e){ s.statusCode=500; s.end(String(e.message||e)); console.log(e.message||e) } }).listen(8123,()=>console.log('dev 8123'));

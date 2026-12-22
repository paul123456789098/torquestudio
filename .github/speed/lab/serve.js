// A static server that behaves like a real host, for measuring a build folder locally:
// brotli/gzip for text, byte ranges for media, a year of cache for files with a hash in the name.   node serve.js <dir> <port>
const http=require('http'),fs=require('fs'),path=require('path'),zlib=require('zlib');
const [,,dir,port]=process.argv;const root=path.resolve(dir);
const MT={'.html':'text/html; charset=UTF-8','.js':'application/javascript; charset=UTF-8','.css':'text/css','.json':'application/json','.svg':'image/svg+xml','.avif':'image/avif','.webp':'image/webp','.jpg':'image/jpeg','.png':'image/png','.mp4':'video/mp4','.glb':'model/gltf-binary','.woff2':'font/woff2','.wasm':'application/wasm'};
const cache=new Map();
const comp=(f,st,enc)=>{const k=f+':'+st.mtimeMs+':'+enc;if(!cache.has(k)){const b=fs.readFileSync(f);cache.set(k,enc==='br'?zlib.brotliCompressSync(b,{params:{[zlib.constants.BROTLI_PARAM_QUALITY]:9}}):zlib.gzipSync(b,{level:9}))}return cache.get(k)};
http.createServer((q,s)=>{try{let u=decodeURIComponent(q.url.split('?')[0]);if(u.endsWith('/'))u+='index.html';if(!path.extname(u)&&fs.existsSync(path.join(root,u+'.html')))u+='.html';const f=path.join(root,u);if(!f.startsWith(root)||!fs.existsSync(f)||fs.statSync(f).isDirectory()){s.writeHead(404);s.end('nf');return}
  const st=fs.statSync(f),ext=path.extname(f),h={'Content-Type':MT[ext]||'application/octet-stream','Accept-Ranges':'bytes','Cache-Control':/\.[0-9a-f]{8,}\./.test(u)?'public, max-age=31536000, immutable':'public,max-age=0,must-revalidate'};
  const ae=q.headers['accept-encoding']||'';
  if(/^(text\/|application\/(javascript|json)|image\/svg)/.test(h['Content-Type'])&&!q.headers.range){const enc=/\bbr\b/.test(ae)?'br':/\bgzip\b/.test(ae)?'gzip':'';if(enc){const b=comp(f,st,enc);h['Content-Encoding']=enc;h['Content-Length']=b.length;h.Vary='Accept-Encoding';s.writeHead(200,h);s.end(b);return}}
  const r=/bytes=(\d*)-(\d*)/.exec(q.headers.range||'');
  if(r){let a=r[1]===''?Math.max(0,st.size-(+r[2])):+r[1],b=r[1]!==''&&r[2]!==''?Math.min(+r[2],st.size-1):st.size-1;if(a>=st.size){s.writeHead(416,{'Content-Range':'bytes */'+st.size});s.end();return}
    h['Content-Range']=`bytes ${a}-${b}/${st.size}`;h['Content-Length']=b-a+1;s.writeHead(206,h);fs.createReadStream(f,{start:a,end:b}).pipe(s);return}
  h['Content-Length']=st.size;s.writeHead(200,h);fs.createReadStream(f).pipe(s)}catch(e){s.writeHead(500);s.end(String(e))}}).listen(+port,'127.0.0.1',()=>console.log('serving',root,'on',port));

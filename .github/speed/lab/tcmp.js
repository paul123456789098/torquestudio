// the letter T close up at rest and faded, old and new, at dpr 2: node tcmp.js <out>
const {chromium}=require('/opt/npm-tools/node_modules/playwright');const out=process.argv[2];
(async()=>{for(const [k,port] of [['old',8650],['new',8651]].filter(x=>!process.env.ONLY||x[0]===process.env.ONLY)){const b=await chromium.launch({args:['--no-sandbox','--ignore-gpu-blocklist','--enable-unsafe-swiftshader']});const p=await (await b.newContext({viewport:{width:1512,height:822},deviceScaleFactor:2})).newPage();const reqs=[];p.on('response',r=>{const u=r.url();if(/\/tq\/|\.ktx2|normal|height|\.bin/.test(u))reqs.push(r.status()+' '+u.replace(/^https?:\/\/[^/]+/,'')+' '+(r.headers()['content-length']||''))});
await p.addInitScript(()=>{for(const C of [window.WebGLRenderingContext,window.WebGL2RenderingContext]){const q=C.prototype.getParameter;C.prototype.getParameter=function(k){const v=q.call(this,k);return k===37446||k===7937?'ANGLE (Apple, ANGLE Metal Renderer: Apple M5, Unspecified Version)':v}}});
await p.route(/cal\.com|googletagmanager|google-analytics|clarity|lfeeder|linkedin/,r=>r.abort());await p.goto('http://127.0.0.1:'+port+'/',{waitUntil:'load'});await p.waitForTimeout(9000);
const t=Date.now();await p.screenshot({path:`${out}-${k}-0.png`,clip:{x:480,y:90,width:560,height:440}});console.log(k,'shot',Date.now()-t);
console.log(k,'\n '+reqs.join('\n '));await b.close()}})();

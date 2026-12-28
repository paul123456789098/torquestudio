import {start} from '../src/main.js'; import {SCENES,IMAGES,ui} from '../src/scenes.js';
const q=new URLSearchParams(location.search), n=k=>q.has(k)?+q.get(k):undefined; const only=q.get('only');
const un=async f=>new Uint8Array(await new Response((await fetch('/out/'+f)).body.pipeThrough(new DecompressionStream('gzip'))).arrayBuffer());
const dbg={d:n('d'),phi:n('phi'),dent:n('dent'),mo:n('mo'),rp:n('rp'),fp:n('fp'),cp:n('cp'),sp:n('sp'),mp:n('mp'),ap:n('ap'),pp:n('pp'),ry:n('ry'),k:n('k')??24,keep:q.has('shot'),env:n('env'),...(q.has('shot')?{y:n('y')||0}:{})};
const app=await start({debug:dbg,blob:async f=>(await fetch('/tex/'+f)).blob(),bytes:un,scenes:only?SCENES.filter(s=>only.split(',').some(o=>s[1].includes(o))):SCENES,images:IMAGES}); ui(app);
if(q.has('shot')){ window.APP=app; for(const v of app.views) if(q.has('pull')&&v.pull!==undefined){ v.dn=true; v.pull=+q.get('pull'); v.gx=170; } } window.READY=1;

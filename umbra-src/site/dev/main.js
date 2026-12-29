import {start} from '../src/page.js';
const q=new URLSearchParams(location.search); const boxes=await fetch('/out/film/boxes.json').then(r=>r.ok?r.json():null).catch(()=>null);
start({reel:async n=>{ const r=await fetch('/out/film/'+n+'.reel'); return r.ok?new Uint8Array(await r.arrayBuffer()):null; },boxes:boxes&&boxes.at,peak:+(q.get('peak')||28),dbg:{plain:q.has('plain'),keep:q.has('shot'),d:+q.get('d')||0}}).then(a=>{ window.APP=a; window.READY=true; });

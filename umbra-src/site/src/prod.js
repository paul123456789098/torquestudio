// the finished page carries its reels inside itself; the first one is opened while the rest are still arriving
import {start} from './page.js'; import boxes from '../../out/film/boxes.json';
const open=s=>{ if(Uint8Array.fromBase64) return Uint8Array.fromBase64(s); const b=atob(s),u=new Uint8Array(b.length); for(let i=0;i<b.length;i++) u[i]=b.charCodeAt(i); return u; };
const reel=n=>new Promise(r=>{ const f=()=>{ const e=document.getElementById('reel-'+n), all=document.readyState!=='loading'; if(e&&(e.nextElementSibling||all)){ const s=e.textContent; e.remove(); r(open(s)); } else if(all&&!e) r(null); else setTimeout(f,25); }; f(); });
const q=new URLSearchParams(location.hash.slice(1)); start({reel,boxes:boxes.at,peak:PEAK,dbg:{d:+q.get('d')||0,keep:q.has('shot')}}).then(a=>{ if(q.has('shot')){ window.APP=a; window.READY=true; } });

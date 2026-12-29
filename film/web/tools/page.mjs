// page.html with the words put in
import {readFileSync} from 'node:fs'; import * as W from '../src/words.js'; const e=s=>s.replace(/&/g,'&amp;').replace(/</g,'&lt;'), h=n=>String(n).padStart(2,'0');
let p=readFileSync(new URL('../src/page.html',import.meta.url),'utf8');
const v={SAY:e(W.SAY),STEPS:W.STEPS.map(s=>`<h3>${s[0]}</h3><p><b>${e(s[1])}</b> ${e(s[2])}</p>`).join(''),DAY:[...Array(24)].map((_,i)=>(6+i)%24).map(x=>`<li>${h(x)}:00 ${e(W.DAY[x])}</li>`).join(''),WORK:W.WORK.map(w=>`<h3>${e(w[0])}</h3><p>${e(w[1])}</p>`).join(''),YEAR0:e(W.YEARS[0][1])};
process.stdout.write(p.replace(/\{\{(\w+)\}\}/g,(_,k)=>v[k]));

import {services,cases,team,SV} from './content.js';
const e=s=>s.replace(/&/g,'&amp;').replace(/</g,'&lt;');
export function build(){const $=s=>document.querySelector(s);
  $('#sl').innerHTML=services.map(s=>`<li><button type="button" class="k">${e(s[0])}</button></li>`).join('');
  const sd=$('#sd');window.__svc=i=>{const s=services[i];sd.innerHTML=`<div class="sp"><h3>${e(s[1]).replace(/\w+(?:-\w+)+/g,'<span class="nb">$&</span>')}</h3>${s[2].length?'<ul>'+s[2].map(t=>`<li>${e(t)}</li>`).join('')+'</ul>':''}<a class="tl" href="${SV}" target="_blank" rel="noopener">Learn more</a></div>`};window.__svc(0);
  [...$('#sl').children].forEach((l,i)=>l.addEventListener('click',()=>window.__svc(i)));
  window.__cases=cases;$('#cl').innerHTML=cases.map((c,i)=>`<article class="ca${i%2?' r':''}"><div class="ln an" data-a="c${i}"><span class="sr">${e(c[0])}</span></div><p class="k cy">${e(c[1])}</p><h3 class="k">${e(c[3])}</h3><div class="cx"><p class="k">${e(c[4])}</p><dl>${c[5].map(m=>`<div><dt class="k">${e(m[0])}</dt><dd class="k">${e(m[1])}</dd></div>`).join('')}</dl></div></article>`).join('');
  const t=(p,i)=>`<article class="tm"><i class="an" data-a="t${i}" role="img" aria-label="${e(p[0])}"></i><div><div class="nm2"><h3 class="k">${e(p[0])}</h3><p class="k b ro">${e(p[1])}</p></div><p class="k bi">${e(p[2])}</p></div></article>`;
  $('#tl').innerHTML=`<div class="fo">${team.slice(0,2).map(t).join('')}</div><div class="co">${team.slice(2).map((p,i)=>t(p,i+2)).join('')}</div>`;
  $('#fm select').insertAdjacentHTML('beforeend',services.map(s=>`<option>${e(s[0])}</option>`).join(''));
  const f=$('#fm'),st=$('#fs');f.addEventListener('submit',ev=>{ev.preventDefault();let bad=null;for(const x of f.querySelectorAll('[required]')){const ok=x.value.trim()&&(x.type!=='email'||/^\S+@\S+\.\S+$/.test(x.value.trim()));x.classList.toggle('bad',!ok);x.setAttribute('aria-invalid',String(!ok));if(!ok&&!bad)bad=x}
    if(bad){st.textContent=bad.type==='email'&&bad.value?'Please check the email address.':'Please fill in the marked fields.';bad.focus();return}
    const d=new FormData(f);st.textContent='Thank you, '+d.get('first').trim()+'. Your email app is opening with the message.';location.href='mailto:hello@cloverstone.ai?subject='+encodeURIComponent('Consultation request, '+d.get('company'))+'&body='+encodeURIComponent(`${d.get('first')} ${d.get('last')}\n${d.get('company')}\n${d.get('email')}\n${d.get('area')||''}\n\n${d.get('msg')}`)});
  f.addEventListener('input',ev=>{ev.target.classList.remove('bad');ev.target.removeAttribute('aria-invalid')})}

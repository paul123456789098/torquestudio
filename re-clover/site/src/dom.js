import {services,cases,team,SV} from './content.js';
const e=s=>s.replace(/&/g,'&amp;').replace(/</g,'&lt;'),nb=s=>e(s).replace(/\w+(?:-\w+)+/g,'<span class="nb">$&</span>');
export const wall=__WALL__;
export function build(){const $=s=>document.querySelector(s);
  // the names stand where they are cut into the stone
  $('#sl').innerHTML=services.map((s,i)=>{const p=wall.pos[i],a=p[0][0]-.70*wall.FS;return`<li style="top:${(a-.95).toFixed(3)}rem;height:${(p[p.length-1][0]-a+1.9).toFixed(3)}rem;width:${(Math.max(...p.map(q=>q[1]))+1.6).toFixed(2)}rem"><button type="button"><span>${e(s[0])}</span></button><p class="mo_">${nb(s[1])}</p></li>`}).join('');
  $('#sd').innerHTML=services.map((s,i)=>`<div class="sp" style="top:${Math.min(wall.pos[i][0][0]-.70*wall.FS-.35,91).toFixed(3)}rem"><h3>${nb(s[1])}</h3>${s[2].length?'<ul>'+s[2].map(t=>`<li>${nb(t)}</li>`).join('')+'</ul>':''}<a class="tl" href="${SV}" target="_blank" rel="noopener" tabindex="-1">Learn more</a></div>`).join('');
  $('#cl').insertAdjacentHTML('beforeend',cases.map(c=>`<article class="ca"><p class="cn"><span class="sr">${e(c[0])}, </span>${e(c[1])}</p><h3>${nb(c[3])}</h3><p>${nb(c[4])}</p><dl>${c[5].map(m=>`<div><dt>${e(m[0])}</dt><dd>${nb(m[1])}</dd></div>`).join('')}</dl></article>`).join(''));
  $('#tl').innerHTML=team.map((p,i)=>`<article style="left:${(3+i*18.075).toFixed(3)}rem"><i class="ph${i}" role="img" aria-label="${e(p[0])}"></i><h3>${e(p[0])}</h3><p class="ro">${e(p[1])}</p><p>${nb(p[2])}</p></article>`).join('');
  $('#fm select').insertAdjacentHTML('beforeend',services.map(s=>`<option>${e(s[0])}</option>`).join(''));
  const f=$('#fm'),st=$('#fs');f.addEventListener('submit',ev=>{ev.preventDefault();let bad=null;for(const x of f.querySelectorAll('[required]')){const ok=x.value.trim()&&(x.type!=='email'||/^\S+@\S+\.\S+$/.test(x.value.trim()));x.classList.toggle('bad',!ok);x.setAttribute('aria-invalid',String(!ok));if(!ok&&!bad)bad=x}
    if(bad){st.textContent=bad.type==='email'&&bad.value?'Please check the email address.':'Please fill in the marked fields.';bad.focus();return}
    const d=new FormData(f);st.textContent='Thank you, '+d.get('first').trim()+'. Your email app is opening with the message.';location.href='mailto:hello@cloverstone.ai?subject='+encodeURIComponent('Consultation request, '+d.get('company'))+'&body='+encodeURIComponent(`${d.get('first')} ${d.get('last')}\n${d.get('company')}\n${d.get('email')}\n${d.get('area')||''}\n\n${d.get('msg')}`)});
  f.addEventListener('input',ev=>{ev.target.classList.remove('bad');ev.target.removeAttribute('aria-invalid')})}

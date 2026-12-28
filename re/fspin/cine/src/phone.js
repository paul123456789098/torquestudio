// the page on a phone: same words and links, another order of things
export const phone=matchMedia('(max-width:820px)').matches;
const D=document,$=(s,r=D)=>r.querySelector(s),mk=(t,c)=>{const e=D.createElement(t);e.className=c;return e};
export function arrange(){D.documentElement.classList.add('m');const top=$('#top'),hero=$('.hero'),slots=$('.slots'),gain=$('.gain'),pm=mk('div','pm'),cap=mk('div','cap'),bar=mk('div','bar');
  top.prepend(pm);cap.append($('h2',slots));bar.append($('.cta',hero));$('.side',slots).remove();$('.names',slots).remove();const cw=mk('div','capw');cw.append(cap);pm.append(cw,hero,slots,mk('div','gap'),bar);
  const intro=mk('div','intro');intro.append(...hero.querySelectorAll('.lead'));gain.prepend(intro);top.after(gain);$('#promo').append(mk('div','room'));$('#partners h2').after(mk('div','whl'));$('#safety .stick').prepend(mk('div','brk'));
  // menu
  const h=$('#hdr'),n=$('nav',h),b=mk('button','menu');b.type='button';b.textContent='Menu';b.setAttribute('aria-expanded','false');b.setAttribute('aria-controls','mnav');n.id='mnav';h.insertBefore(b,n);
  const set=v=>{D.documentElement.classList.toggle('open',v);b.setAttribute('aria-expanded',String(v));b.textContent=v?'Close':'Menu'};b.addEventListener('click',()=>set(!D.documentElement.classList.contains('open')));n.addEventListener('click',e=>{if(e.target.closest('a'))set(false)});addEventListener('keydown',e=>{if(e.key==='Escape')set(false)});return pm}

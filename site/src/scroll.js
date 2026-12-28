// one smoothing for the whole page. the browser still owns the scroll position: keys, scrollbar, anchors all work
export const sc = { y: 0, t: 0, v: 0, lock: 0, busy: false, side: null };
let own = -1;
export const max = () => document.documentElement.scrollHeight - innerHeight;
export function initScroll() {
  sc.y = sc.t = scrollY;
  addEventListener('wheel', e => {
    if (e.ctrlKey || e.defaultPrevented) return; if (sc.lock) { if (!e.target.closest('[data-scroll]')) e.preventDefault(); return }
    const k = e.deltaMode === 1 ? 18 : e.deltaMode === 2 ? innerHeight : 1; if (Math.abs(e.deltaX) > Math.abs(e.deltaY) * 1.4) { if (sc.side?.(e.deltaX * k, e.clientY)) e.preventDefault(); return } e.preventDefault();
    sc.t = Math.min(max(), Math.max(0, sc.t + e.deltaY * k));
  }, { passive: false });
  // the same smoothing for the keys
  addEventListener('keydown', e => {
    if (e.defaultPrevented || e.ctrlKey || e.metaKey || e.altKey || e.target.closest?.('input,textarea,select')) return; if (e.key === ' ' && e.target.closest?.('button,a')) return; const H = innerHeight * .86;
    const k = { ArrowDown: 96, ArrowUp: -96, PageDown: H, PageUp: -H, ' ': e.shiftKey ? -H : H, Home: -1e9, End: 1e9 }[e.key]; if (!k || sc.lock && e.target.closest?.('[data-scroll]')) return; e.preventDefault(); if (!sc.lock) sc.t = Math.min(max(), Math.max(0, sc.t + k));
  });
  addEventListener('scroll', () => { if (Math.abs(scrollY - own) > 1.2) { sc.t = scrollY; if (Math.abs(scrollY - sc.y) > innerHeight * .9 || !sc.busy) sc.y = scrollY } }, { passive: true });
}
export function tickScroll(dt) {
  const d = sc.t - sc.y, a = sc.y; if (Math.abs(d) > .12) { sc.busy = true; sc.y += d * (1 - Math.exp(-dt * 10.5)); own = sc.y; scrollTo(0, sc.y); sc.y = Math.abs(scrollY - sc.y) > 2 ? scrollY : sc.y } else { if (sc.busy && d) { sc.y = sc.t; own = sc.y; scrollTo(0, sc.y) } sc.busy = false; if (!d) sc.y = scrollY, sc.t = scrollY }
  const v = (sc.y - a) / Math.max(dt, .004); sc.v += (v - sc.v) * (1 - Math.exp(-dt * 14)); if (Math.abs(sc.v) < .5 && !sc.busy) sc.v = 0; return sc.y !== a;
}
export function go(y, now) { sc.t = Math.min(max(), Math.max(0, y)); if (now) { sc.y = own = sc.t; scrollTo(0, sc.t) } }

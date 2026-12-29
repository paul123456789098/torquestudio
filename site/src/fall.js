// six hundred and forty trays go over one after another and write their own number. the page is the hand that pushes the first one, and it can take it back
import { clamp } from './stage.js'; import { lerp, sm } from './gl.js'; import { Projector, SHOW } from './cine.js'; import { WALLV } from './keep.js';
/* the wall with slits still stands in front when the film starts and opens up. at the end the reel runs out into white */
const FRAG = SHOW + /* glsl */`uniform float uSl, uL, uSw, uP, uW, uWh;
float cv(float x, float w){ return floor(x/uP)*w+min(mod(x, uP), w); }
void main(){ vec2 f = gl_FragCoord.xy, p = vec2((f.x-uO.x)/uD+uO.z, (uO.y-f.y)/uD+uO.w), q = (p-uFit.xy)/uFit.zw; vec3 c;
  if(uWh<.999){ vec3 y = up(seen(f))*uEx; float jit = .8+.2*fract(sin(uGo.x*12.9898)*43758.5453), k = clamp(uWh*1.5-.5*(1.-q.x)*(1.-uWh), 0., 1.); y = y*(1.+k*k*9.)+(vec3(1.,.30,.05)*2.6*k*jit+vec3(1.,.86,.66)*14.*k*k*k)*k; c = dn(y); } else c = vec3(1.);
  c = clamp(grain(c, f), 0., 1.); c = mix(c, vec3(.957,.965,.969), smoothstep(.55, .84, uWh));
  if(uSl<.999){ float w = mix(uW, uP, uSl), L = max(uL, 1./uD), s = p.x-uSw, a = (cv(s+L*.5, w)-cv(s-L*.5, w))/L; a = min(a*mix(1., uP/w, smoothstep(.12, 1.05, L/uP)), 1.); c = sqrt(mix(vec3(.00038,.00038,.00055), c*c, a)); }
  gl_FragColor = vec4(c, 1.); }`;
export class Fall {
  constructor(st, take, keep) { this.st = st; this.keep = keep; this.el = document.querySelector('#batch'); this.pin = this.el.querySelector('.pin'); this.num = document.querySelector('#num'); this.pj = new Projector(st, take, null, { uSl: { value: 1 }, uWh: { value: 0 }, ...WALLV }, FRAG); this.lag = take.h.lag || Array.from({ length: 10 }, (_, r) => Math.abs(r - 4.6) * 1.25 + .8); this.u = 0 }
  layout(S) { const { H } = S, h = this.hh = Math.min(H, 900); this.V = S.P; this.len = Math.round(S.P ? H * 1.39 : h * 1.94); this.el.style.height = H + this.len + 'px'; this.y0 = this.el.getBoundingClientRect().top + scrollY; this.s = -1 }
  rect(S) { return { x: 0, y: clamp(S.y, this.y0, this.y0 + this.len), w: S.W, h: S.H } }
  /* how many still stand: the front runs through ten rows of sixty-four */
  standing(u) { let n = 640; for (const l of this.lag) n -= clamp(Math.ceil(u * 82 - l - .6), 0, 64); return n }
  update(S, vis) {
    if (!vis) return false; const { W, H } = S, h1 = this.hh, y = S.y - this.y0, s = clamp((y - h1 * .03) / (this.len - h1 * .34)); let d = y !== this.s; this.s = y; this.live = true; const u = this.u = s, P = this.pj, q = P.u; this.keep.wall(S);
    q.uSl.value = S.calm ? 1 : sm(.0, 1, clamp((y + H * .40) / (H * .48))); q.uWh.value = clamp((y - this.len + h1 * .27) / (h1 * .31)); this.white = q.uWh.value > .5; const out = q.uWh.value > .72; if (out !== this.out) { this.out = out; this.pin.style.color = out ? '#f4f6f7' : '' } if (q.uSl.value < 1 && this.keep.L > 0) d = true;
    // a narrow screen: the picture is a window between the words and the number, it walks along the row and then steps back
    if (this.V) { const t = H * .232, h = H * .533, w = lerp(.17, .83, sm(.06, .80, u)), z = lerp(1, W / 1920 / Math.max(W / 1920, h / 1080) * 1.02, sm(.82, 1, u)); P.fit(W, h, w, .5, z); const F = P.u.uFit.value; F.y = t + (h - F.w) * .5; F.x = z < .999 ? lerp(F.x, (W - F.z) / 2, sm(.82, 1, u)) : F.x } else P.fit(W, H, .5, .5);
    if (P.lean(S, 14, 8, .5)) d = true; if (P.go(u, S.dt, S.calm)) d = true; const n = this.standing(u); if (n !== this.n) { this.n = n; this.num.textContent = n } return d;
  }
  real(st, c) { if (this.pj.u.uWh.value < .999) this.pj.work(st, c) }
  comp(st, c) { this.pj.draw(st, c, this.pj.u.uWh.value >= .999) }
}

import { metal } from './metal.js';
const BLUE = [.010, .050, .34], SILVER = [.83, .855, .89], IN_B = [.05, .08, .17], IN_S = [.26, .29, .35], IN_M = [.10, .118, .155];
export function materialsFor(tex = {}) {
  const st = 16.5, a = -.62; // Geneva stripes: pitch and direction
  const M = {
    // coin
    ...Object.fromEntries(['eur', 'usd', 'gbp', 'chf'].map(k => ['sun_' + k, metal({ finish: 'flinque', base: SILVER, rough: .10, fan: .25, grain: .17, pitch: [180, 26, 1.1], smudge: .3, fans: 9, inner: k === 'chf' ? [.30, .03, .05] : [.05, .085, .19], face: tex[k] })])),
    flag: metal({ finish: 'brush', base: SILVER, rough: .11, fan: .30, grain: .07, pitch: [260, 1, 0], smudge: .3, fans: 8, inner: IN_S }),
    en_red: metal({ finish: 'flinque', base: [.80, .80, .82], base2: [.50, .0004, .008], rough: .12, fan: .30, grain: .13, pitch: [180, 26, 1.1], smudge: .3, coat: .30, inner: IN_S }),
    en_navy: metal({ finish: 'flinque', base: [.80, .82, .86], base2: [.0008, .012, .190], rough: .12, fan: .30, grain: .13, pitch: [180, 26, 1.1], smudge: .3, coat: .30, inner: IN_S }),
    redm: metal({ base: [.52, .010, .032], rough: .07, smudge: .35, inner: [.17, .03, .04] }),
    edge_r: metal({ base: [.50, .010, .032], rough: .11, smudge: .5, inner: [.17, .03, .04] }),
    pol: metal({ base: SILVER, rough: .07, smudge: .5, inner: IN_S }),
    blue: metal({ base: BLUE, rough: .06, smudge: .35, inner: IN_B }),
    edge: metal({ base: BLUE, rough: .11, smudge: .5, inner: IN_B }),
    // movement
    geneva: metal({ gemk: 1, finish: 'geneva', base: [.80, .825, .86], rough: .12, fan: .30, grain: .06, pitch: [st, Math.cos(a), Math.sin(a)], smudge: .2, fans: 8, inner: IN_M }),
    geneva2: metal({ gemk: 1, finish: 'geneva', base: [.80, .825, .86], rough: .12, fan: .30, grain: .06, pitch: [st * 1.7, Math.cos(a + .9), Math.sin(a + .9)], smudge: .2, fans: 8, inner: IN_M }),
    perl: metal({ gemk: 1, finish: 'perlage', base: [.70, .73, .78], rough: .13, fan: .34, grain: .06, pitch: [27, 26, 0], smudge: .15, fans: 7, inner: IN_M }),
    pol_b: metal({ gemk: 1, base: [.88, .90, .93], rough: .05, smudge: .15, inner: IN_M }),
    sideb: metal({ finish: 'brush', base: [.74, .77, .82], rough: .22, fan: .25, grain: .05, pitch: [260, 1, 0], smudge: .1, fans: 7, inner: IN_M }),
    brushs: metal({ gemk: 1, finish: 'brush', base: [.78, .80, .84], rough: .18, fan: .40, grain: .08, pitch: [300, 1, 0], smudge: .1, fans: 7, inner: IN_M }),
    turn: metal({ gemk: 1, finish: 'turn', base: [.80, .82, .86], rough: .12, fan: .30, grain: .08, pitch: [420, 0, 0], smudge: .1, fans: 8, inner: IN_M }),
    turnp: metal({ gemk: 1, finish: 'turn', base: [.62, .65, .71], rough: .24, fan: .45, grain: .06, pitch: [300, 0, 0], smudge: .1, fans: 7, inner: IN_M }),
    snail: metal({ finish: 'snail', base: [.82, .845, .88], rough: .11, fan: .30, grain: .10, pitch: [260, 0, 0], smudge: .1, fans: 7, inner: IN_M }),
    sunb: metal({ finish: 'sun', base: [.80, .825, .86], rough: .12, fan: .30, grain: .10, pitch: [150, 0, 0], smudge: .1, fans: 8, inner: IN_M }),
    waveb: metal({ finish: 'wave', base: BLUE, rough: .09, grain: .22, pitch: [70, 44, .010], smudge: .15, inner: IN_B }),
    flinb: metal({ finish: 'flinque', base: BLUE, rough: .08, fan: .22, grain: .20, pitch: [96, 90, .55], smudge: .15, fans: 9, inner: IN_B }),
    spring: metal({ base: [.012, .060, .42], rough: .12, smudge: 0, inner: IN_B, double: true, spring: true }),
    gold: metal({ base: [.86, .70, .48], rough: .10, smudge: .1, inner: [.2, .16, .12] }),
    dayb: metal({ finish: 'turn', base: [.008, .036, .24], rough: .16, fan: .30, grain: .05, pitch: [380, 0, 0], smudge: .15, fans: 9, inner: IN_B }),
    print: metal({ finish: 'frost', base: [.93, .94, .96], rough: .42, grain: .2, smudge: 0, inner: IN_S }),
    ink: metal({ base: [.004, .016, .115], rough: .42, smudge: 0, inner: IN_B }),
    redix: metal({ base: [.50, .003, .018], rough: .34, smudge: 0, inner: [.17, .03, .04] }),
    dark: metal({ base: [.02, .022, .03], rough: .5, smudge: 0, inner: [.05, .05, .06] }),
    // props
    bez: metal({ finish: 'turn', base: [.80, .82, .86], rough: .13, fan: .34, grain: .08, pitch: [230, 0, 0], smudge: .25, fans: 9, inner: IN_S }),
    floorb: metal({ finish: 'flinque', base: BLUE, rough: .10, fan: .26, grain: .22, pitch: [150, 30, .9], smudge: .1, fans: 9, inner: IN_B }),
    wallb: metal({ finish: 'brush', base: [.66, .69, .75], rough: .20, fan: .30, grain: .06, pitch: [240, 1, 0], smudge: .1, fans: 7, inner: IN_M }),
    quills: metal({ base: [.90, .92, .95], rough: .07, smudge: .15, inner: IN_M }),
    brushx: metal({ finish: 'brush', base: SILVER, rough: .14, fan: .34, grain: .08, pitch: [190, 1, 0], smudge: .3, fans: 9, inner: IN_S }),
    brushy: metal({ finish: 'brush', base: SILVER, rough: .14, fan: .34, grain: .08, pitch: [210, 0, 1], smudge: .0, fans: 9, inner: IN_S }),
    brusha: metal({ finish: 'brush', base: SILVER, rough: .15, fan: .34, grain: .08, pitch: [44, 1, 0], smudge: .3, fans: 9, inner: IN_S }),
    gsun: metal({ finish: 'sun', base: SILVER, rough: .12, fan: .32, grain: .10, pitch: [150, 0, 0], smudge: .2, fans: 9, inner: IN_S }),
    gturn: metal({ finish: 'turn', base: SILVER, rough: .12, fan: .30, grain: .08, pitch: [300, 0, 0], smudge: .1, fans: 8, inner: IN_S }),
    flinb2: metal({ finish: 'flinque', base: BLUE, rough: .08, fan: .24, grain: .20, pitch: [140, 34, .8], smudge: .15, fans: 9, inner: IN_B }),
    pol_f: metal({ base: SILVER, rough: .06, smudge: .25, inner: IN_S }),
    blueq: metal({ base: BLUE, rough: .06, smudge: .2, inner: IN_B }),
    wordS: metal({ base: [.86, .885, .92], rough: .07, smudge: .25, inner: [.10, .15, .30] }),
    lod: metal({ finish: 'lod', inst: 1, base: SILVER, base2: BLUE, rough: .11, fan: .34, grain: .12, smudge: .2, fans: 7, inner: IN_S, face: tex.eur }),
    porc: metal({ base: BLUE, rough: .06, smudge: .35, inner: IN_B, quill: true }),
    word: metal({ base: BLUE, rough: .07, smudge: .25, inner: IN_B }),
    ruby: metal({ finish: 'gem', base: [.62, .001, .020], rough: .04, smudge: 0, inner: [.3, .02, .06] }),
  };
  materialsFor.last = M;
  return h => M[h.mat] || (console.log('no material', h.name, h.mat), M.pol);
}

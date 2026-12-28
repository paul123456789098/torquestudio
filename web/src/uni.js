import * as T from 'three';
export function uniforms(L) {
  const v = a => new T.Vector3(...a), K = ['key', 'top', 'south'], S = ['warm', 'pink'], u = x => ({ value: x });
  return {
    uCam: u(new T.Vector3()), uExp: u(Math.pow(2, -.35)), uPow: u(1), uLP: u(K.map(k => v(L[k].p))), uLU: u(K.map(k => v(L[k].u))), uLV: u(K.map(k => v(L[k].v))), uLN: u(K.map(k => v(L[k].n))), uLR: u(K.map(k => L[k].r)), uLS: u(K.map(k => L[k].s)), uLC: u(K.map(() => v([1, .965, .92]))),
    uSP: u(S.map(k => v(L[k].p))), uSU: u(S.map(k => v(L[k].u))), uSV: u(S.map(k => v(L[k].v))), uSN: u(S.map(k => v(L[k].n))), uSC: u(S.map(k => v(L[k].c).multiplyScalar(L[k].s))), uSH: u(S.map(k => new T.Vector2(L[k].w, L[k].h))),
    tN: u(null), tEnv: u(null), tEnvB: u(null), uEnvK: u(6), uW: u(new T.Vector3()), uRot: u(0), uBall: u(new T.Vector4(0, 0, 0, BALLR)), tTop: u(null), tStat: u(null), tTR: u(null), tGround: u(null), uGround: u(new T.Vector4(-.66, -1.2, 1 / 1.32, 1 / 1.82)), uGl: u(1), uGs: u(1), uFloor: u(new T.Vector3()), uFl: u(1)
  };
}
const BALLR = .0105;

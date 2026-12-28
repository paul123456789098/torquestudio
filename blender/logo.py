"""Porcupine outline from the official Spiko logo, sampled to a polygon (x right, y up, centred, 1 unit = coin radius)."""
import re, math, numpy as np
LOGO_D = open(__file__.rsplit('/',1)[0]+'/porcupine.d').read().strip()

def parse(d):
    tok = re.findall(r'[MLHVCZ]|-?\d*\.?\d+(?:e-?\d+)?', d)
    i = 0; cur = (0.,0.); start = None; subs = []; segs = []; cmd = None
    def num():
        nonlocal i; v = float(tok[i]); i += 1; return v
    while i < len(tok):
        if tok[i].isalpha(): cmd = tok[i]; i += 1
        if cmd == 'M':
            cur = (num(), num()); start = cur; segs = []; subs.append(segs); cmd = 'L'
        elif cmd == 'L': p = (num(), num()); segs.append(('L', cur, p)); cur = p
        elif cmd == 'H': p = (num(), cur[1]); segs.append(('L', cur, p)); cur = p
        elif cmd == 'V': p = (cur[0], num()); segs.append(('L', cur, p)); cur = p
        elif cmd == 'C':
            a = (num(), num()); b = (num(), num()); p = (num(), num()); segs.append(('C', cur, a, b, p)); cur = p
        elif cmd == 'Z':
            if cur != start: segs.append(('L', cur, start))
            cur = start
    return subs

def sample(segs, step):
    """returns points and a corner flag (segment joints where the tangent turns sharply)"""
    P = []; J = []
    for s in segs:
        if s[0] == 'L':
            a, b = np.array(s[1]), np.array(s[2]); n = max(1, int(np.ceil(np.linalg.norm(b-a)/step)))
            pts = [a+(b-a)*k/n for k in range(n)]
        else:
            a, b, c, d = map(np.array, s[1:]); L = np.linalg.norm(b-a)+np.linalg.norm(c-b)+np.linalg.norm(d-c)
            if L < 1e-6: continue
            n = max(2, int(np.ceil(L/step))); t = np.arange(n)/n
            pts = [(1-u)**3*a+3*(1-u)**2*u*b+3*(1-u)*u*u*c+u**3*d for u in t]
        for k, p in enumerate(pts): P.append(p); J.append(k == 0)
    P = np.array(P); J = np.array(J)
    keep = np.linalg.norm(P-np.roll(P, 1, 0), axis=1) > 1e-5
    return P[keep], J[keep]

def porcupine(width=1.04, cx=0.034, cy=0.072, step=0.06):
    subs = parse(LOGO_D); out = []
    allp = np.concatenate([sample(s, step)[0] for s in subs])
    x0, y0 = allp.min(0); x1, y1 = allp.max(0); k = width/(x1-x0)
    for s in subs:
        P, J = sample(s, step); Q = np.stack([(P[:,0]-(x0+x1)/2)*k+cx, -(P[:,1]-(y0+y1)/2)*k+cy], 1); out.append((Q, J))
    return out

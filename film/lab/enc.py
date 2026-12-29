# clean linear layers -> coded pictures for the page
import numpy as np, cv2, os, sys, json, subprocess, zlib
W3 = '/home/claude/film/web/a/'; os.makedirs(W3, exist_ok=True)
A_, M_ = .010, 10.
def code(x): return np.log2(1 + np.clip(x, 0, M_) / A_) / np.log2(1 + M_ / A_)
def avif(b, p, crf, spd=5, pix='yuv444p', aq=0): # b uint8 h,w,3 or h,w
    g = b.ndim == 2; h, w = b.shape[:2]; r = subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'gray' if g else 'rgb24', '-s', f'{w}x{h}', '-i', '-', '-vf', 'scale=in_range=full:out_range=full' + ('' if g else ':out_color_matrix=bt709'), '-c:v', 'libaom-av1', '-still-picture', '1', '-crf', str(crf), '-cpu-used', str(spd), '-aom-params', f'aq-mode={aq}', '-pix_fmt', 'gray' if g else pix, '-color_range', 'pc', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'iec61966-2-1', '-f', 'avif', p], input=b.tobytes(), capture_output=True)
    if r.returncode: print(r.stderr.decode()[-600:])
    return os.path.getsize(p)
u8 = lambda x: (np.clip(x, 0, 1) * 255 + .5).astype(np.uint8)
def size(x, w): return x if w is None or w == x.shape[1] else cv2.resize(x, (w, round(x.shape[0] * w / x.shape[1])), interpolation=cv2.INTER_AREA if w < x.shape[1] else cv2.INTER_CUBIC)
SZ = {}
def light(x, name, crf=28, w=None, top=4., **k): # returns the gain the page multiplies with
    x = np.maximum(size(x.astype('f4'), w), 0); t = float(np.percentile(x.max(-1), 99.95)); g = float(np.clip(top / max(t, 1e-5), .02, 200)); SZ[name] = avif(u8(code(x * g)), W3 + name + '.avif', crf, **k); return round(1 / g, 7)
def mask(x, name, crf=22, w=None, **k): SZ[name] = avif(u8(size(x.astype('f4'), w)), W3 + name + '.avif', crf, **k)
def packz(q, name, bits=12): # a map of numbers 0..1, plane predictor and deflate
    q = np.round(np.clip(q, 0, 1) * (2 ** bits - 1)).astype(np.int32); h, w = q.shape; P = np.zeros_like(q); P[1:, 1:] = q[1:, :-1] + q[:-1, 1:] - q[:-1, :-1]; P[0, 1:] = q[0, :-1]; P[1:, 0] = q[:-1, 0]; r = q - P; u = np.where(r >= 0, r * 2, -r * 2 - 1).astype(np.uint32); lo = np.minimum(u, 255).astype(np.uint8); ex = u[u >= 255].astype(np.uint16); co = zlib.compressobj(9, zlib.DEFLATED, -15); b = np.array([w, h | (bits - 12) << 12, len(ex) & 65535, len(ex) >> 16], np.uint16).tobytes() + co.compress(ex.tobytes() + lo.tobytes()) + co.flush(); open(W3 + name + '.z', 'wb').write(b); SZ[name] = len(b)
def meta(**k): f = W3 + 'meta.json'; d = json.load(open(f)) if os.path.exists(f) else {}; d.update(k); json.dump(d, open(f, 'w')); 
def report(): print({k: round(v / 1024) for k, v in SZ.items()}, 'KB, together', round(sum(SZ.values()) / 1024), flush=True)

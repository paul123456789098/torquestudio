# the film stock: the same arithmetic runs in the page (GLSL) and here
import numpy as np, cv2
A2 = np.array([[.6274, .3293, .0433], [.0691, .9195, .0113], [.0164, .0880, .8956]]); INS = np.array([[.856627153315983, .0951212405381588, .0482516061458583], [.137318972929847, .761241990602591, .101439036467562], [.11189821299995, .0767994186031903, .811302368396859]]); OUTS = np.array([[1.1271005818144368, -.11060664309660323, -.016493938717834573], [-.1413297634984383, 1.157823702216272, -.016493938717834257], [-.14132976349843826, -.11060664309660294, 1.2519364065950405]]); B2 = np.array([[1.6605, -.5876, -.0728], [-.1246, 1.1329, -.0083], [-.0182, -.1006, 1.1187]])
TEAL = np.array([[1.02, -.02, .0], [.0, .965, .035], [-.01, .10, .91]], 'f4') # skies of this film lean to teal
def agx(x, slope=(1., 1., 1.), offset=(0., 0., 0.), power=(1., 1., 1.), sat=1.):
    c = np.maximum(np.maximum(x, 0) @ TEAL.T, 0) @ (INS @ A2).T.astype(np.float32); c = np.clip((np.log2(np.maximum(c, 1e-10)) + 12.47393) / 16.5, 0, 1); c2 = c * c; c4 = c2 * c2; c = 15.5 * c4 * c2 - 40.14 * c4 * c + 31.96 * c4 - 6.868 * c2 * c + .4298 * c2 + .1191 * c - .00232
    c = np.power(np.maximum(c * np.float32(slope) + np.float32(offset), 0), np.float32(power)); l = (c @ np.float32([.2126, .7152, .0722]))[..., None]; c = l + (c - l) * sat; c = c @ OUTS.T.astype(np.float32); c = np.maximum(c, 0) ** 2.2; c = c @ B2.T.astype(np.float32); c = np.clip(c, 0, 1); return np.where(c <= .0031308, c * 12.92, 1.055 * c ** (1 / 2.4) - .055)
LOOK = dict(slope=(1.06, 1.02, .97), offset=(-.012, -.004, .008), power=(1.22, 1.20, 1.16), sat=1.28)
def bloom(x, k=.10, hal=.05): # light spilling in the lens, red spilling in the film base
    h, w = x.shape[:2]; o = np.zeros_like(x); s = w / 1512; b = x
    for r, a in ((4, .34), (12, .28), (36, .22), (110, .16)): o += a * cv2.GaussianBlur(np.minimum(x, 40.), (0, 0), r * s)
    hl = cv2.GaussianBlur(np.maximum(np.minimum(x, 40.) - .9, 0), (0, 0), 7 * s) * np.float32([1., .28, .06]); return x * (1 - k) + o * k + hl * hal
def grain(x, seed=1, k=.030): # x display 0..1
    r = np.random.default_rng(seed); h, w = x.shape[:2]; g = r.normal(size=(h, w, 3)).astype(np.float32); g = cv2.GaussianBlur(g, (0, 0), .62); g = g / g.std() * .55 + (g.mean(-1, keepdims=True)) / g.mean(-1).std() * .75; l = x.mean(-1, keepdims=True); return x + g * k * (.35 + 1.5 * np.sqrt(np.clip(l * (1 - l), 0, 1)))
def vig(x, k=.30): h, w = x.shape[:2]; y, q = np.mgrid[0:h, 0:w]; r2 = ((q - w / 2) ** 2 + (y - h / 2) ** 2) / (w / 2) ** 2; return x * (1 / (1 + k * r2) ** 2)[..., None].astype(np.float32)
def develop(x, ev=0., look=LOOK, b=.10, h=.05, g=.030, v=.30, seed=1): x = np.float32(x) * 2. ** ev; return np.clip(grain(agx(bloom(vig(x, v), b, h), **look), seed, g), 0, 1)
def save(p, d, q=93): cv2.imwrite(p, (np.clip(d, 0, 1)[..., ::-1] * 255 + .5).astype(np.uint8), [1, q])

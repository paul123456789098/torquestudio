from comp import *
L = S.L; W, H = 760, 420
Q = {
 's3': dict(sun=(-62, 17), az=(-46, 46), el=(-2, 40), gain=.16, sunC=(20., 14., 9.), ly=[L(8800, 9400, .40, .00030, 80e3, 12e3, 2.6e3, .7, .22, 3e3, 7e3, 0.), L(1300, 2500, .34, .030, 26e3, 5.0e3, 1.0e3, .55, 1., 6e3, 11e3, 2.)], ev=-.6),
 's4': dict(sun=(-58, 12), az=(-44, 44), el=(-2, 34), gain=.20, sunC=(24., 14., 7.5), ly=[L(8800, 9500, .52, .00045, 70e3, 12e3, 2.6e3, .7, .20, 23e3, 9e3, 0.), L(3300, 3650, .26, .016, 40e3, 2.6e3, .7e3, .6, .45, 2e3, 5e3, 1.4)], ev=-.6),
 's5': dict(sun=(-138, 13), az=(-40, 40), el=(-2, 34), gain=.034, sunC=(19., 14.4, 10.2), ly=[L(800, 2600, .38, .014, 30e3, 5.0e3, 1.1e3, .60, 1., 47e3, 13e3, 1.8, 2.), L(1500, 7600, .72, .0050, 64e3, 11e3, 2.0e3, .50, 1., 64e3, 23e3, 2.2, 2.2), L(7600, 9800, 1., .0060, 90e3, 16e3, 4e3, .20, .6, 1e3, 2e3, .6, 4.)], ev=.2, ambT=(.30, .46, .62), ambB=(.26, .40, .48), haze=70e3, con=1.38),
 'spring': dict(sun=(-94, 17), az=(-42, 42), el=(-2, 36), gain=.15, sunC=(18., 15., 12.), ly=[L(8800, 9500, .46, .00036, 70e3, 12e3, 2.6e3, .7, .22, 71e3, 33e3, 0.), L(1300, 2700, .36, .030, 26e3, 5.0e3, 1.0e3, .55, 1., 36e3, 21e3, 2.)], ev=-.9),
 'summer': dict(sun=(-98, 24), az=(-42, 42), el=(-2, 36), gain=.15, sunC=(18., 15.5, 12.5), ly=[L(8800, 9500, .52, .00040, 70e3, 12e3, 2.6e3, .7, .20, 43e3, 19e3, 0.), L(1400, 4600, .30, .026, 30e3, 7.0e3, 1.3e3, .55, 1., 12e3, 45e3, 2.2)], ev=-1.1),
 'autumn': dict(sun=(-88, 13), az=(-42, 42), el=(-2, 36), gain=.17, sunC=(20., 11., 5.6), ly=[L(2400, 2850, .52, .020, 36e3, 3.4e3, .8e3, .6, .40, 9e3, 6e3, 1.5)], ev=-.5),
 'winter': dict(sun=(-92, 10), az=(-42, 42), el=(-2, 36), gain=.20, sunC=(9., 6.6, 5.2), ly=[L(1500, 2500, .92, .008, 44e3, 7e3, 1.7e3, .5, .35, 2e3, 13e3, 1.2, 1.3)], ev=-.2, ambT=(2.4, 2.7, 3.1), ambB=(1.6, 1.75, 2.0))}
def make(k, w, h):
    import pyoidn, os; q = Q[k]; f = '/home/claude/film/sky/%s_%d_%d_t.npy' % (k, w, h)
    if os.path.exists(f): return np.load(f)
    az = np.linspace(*q['az'], w); el = np.linspace(q['el'][1], q['el'][0], h); im, _ = S.render(k, az, el, q['sun'], q['ly'], sunC=q['sunC'], ambT=q.get('ambT'), ambB=q.get('ambB'), steps=170, haze=q.get('haze', 70e3)); im = np.maximum(pyoidn.denoise(np.ascontiguousarray(im), hdr=True), 0) * q['gain']
    if 'con' in q: m = np.percentile(im, 50); im = (im / m) ** q['con'] * m
    o = int(w * .2); t = np.linspace(0, 1, o)[None, :, None]; t = t * t * (3 - 2 * t); a = im[:, :w - o].copy(); a[:, :o] = im[:, :o] * t + im[:, w - o:] * (1 - t); im = a.astype('f4') # goes round without an end
    np.save(f, im); return im
if __name__ == '__main__':
    ks = sys.argv[1:] or list(Q); o = [film.develop(make(k, W, H), Q[k]['ev'] - 1., g=.004, look=dict(slope=(1.06, 1.02, .98), offset=(-.018, -.008, .004), power=(1.28,) * 3, sat=1.35)) for k in ks]
    if len(o) % 2: o.append(np.zeros_like(o[0]))
    film.save('/tmp/skies.jpg', np.vstack([np.hstack(o[i:i + 2]) for i in range(0, len(o), 2)]))

from comp import *
L = S.L; W, H = 760, 420
Q = {
 's3': dict(sun=(-62, 17), az=(-46, 46), el=(-2, 40), gain=.16, sunC=(20., 14., 9.), ly=[L(8800, 9400, .40, .00030, 80e3, 12e3, 2.6e3, .7, .22, 3e3, 7e3, 0.), L(1300, 2500, .34, .030, 26e3, 5.0e3, 1.0e3, .55, 1., 6e3, 11e3, 2.)], ev=-.6),
 's4': dict(sun=(-58, 12), az=(-44, 44), el=(-2, 34), gain=.20, sunC=(24., 14., 7.5), ly=[L(8800, 9500, .52, .00045, 70e3, 12e3, 2.6e3, .7, .20, 23e3, 9e3, 0.), L(3300, 3650, .26, .016, 40e3, 2.6e3, .7e3, .6, .45, 2e3, 5e3, 1.4)], ev=-.6),
 's5': dict(sun=(-138, 13), az=(-40, 40), el=(-3, 40), gain=.10, sunC=(16., 10.5, 6.2), ly=[L(900, 3600, .74, .020, 30e3, 8.2e3, 1.6e3, .50, .8, 4e3, 3e3, 1.6, 1.8)], ev=.2, ambT=(1.0, 1.3, 1.6), ambB=(.35, .55, .68)),
 'spring': dict(sun=(-66, 27), az=(-42, 42), el=(-2, 36), gain=.15, sunC=(18., 15., 12.), ly=[L(1200, 2700, .40, .035, 22e3, 5.2e3, 1.0e3, .55, 1., 16e3, 2e3, 2.)], ev=-.9),
 'summer': dict(sun=(-72, 38), az=(-42, 42), el=(-2, 36), gain=.15, sunC=(18., 15.5, 12.5), ly=[L(8800, 9400, .34, .00022, 80e3, 12e3, 2.6e3, .7, .22, 33e3, 17e3, 0.), L(1500, 3900, .24, .040, 30e3, 6.0e3, 1.1e3, .5, 1., 5e3, 22e3, 2.4)], ev=-1.1),
 'autumn': dict(sun=(-60, 13), az=(-42, 42), el=(-2, 36), gain=.17, sunC=(20., 11., 5.6), ly=[L(2400, 2850, .52, .020, 36e3, 3.4e3, .8e3, .6, .40, 9e3, 6e3, 1.5)], ev=-.5),
 'winter': dict(sun=(-52, 9), az=(-42, 42), el=(-2, 36), gain=.20, sunC=(9., 6.6, 5.2), ly=[L(1400, 2300, .66, .012, 40e3, 9e3, 2.0e3, .45, .35, 2e3, 3e3, 1.2, 1.6)], ev=-.2, ambT=(2.4, 2.7, 3.1), ambB=(1.6, 1.75, 2.0))}
def make(k, w, h): q = Q[k]; az = np.linspace(*q['az'], w); el = np.linspace(q['el'][1], q['el'][0], h); im, _ = S.render(k, az, el, q['sun'], q['ly'], sunC=q['sunC'], ambT=q.get('ambT'), ambB=q.get('ambB')); return im * q['gain']
if __name__ == '__main__':
    ks = sys.argv[1:] or list(Q); o = [film.develop(make(k, W, H), Q[k]['ev'] - 1., g=.004, look=dict(slope=(1.06, 1.02, .98), offset=(-.018, -.008, .004), power=(1.28,) * 3, sat=1.35)) for k in ks]
    if len(o) % 2: o.append(np.zeros_like(o[0]))
    film.save('/tmp/skies.jpg', np.vstack([np.hstack(o[i:i + 2]) for i in range(0, len(o), 2)]))

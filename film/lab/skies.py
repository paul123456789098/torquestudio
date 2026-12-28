from comp import *
import time
W, H = 640, 400; az = np.linspace(-34, 34, W); el = np.linspace(42, -1, H); sun = (10.6, 5.2); L = S.L; V = {
 'clear': [L(8800, 9500, .40, .00012, 70e3, 18e3, 4.5e3, .35, .25, 12e3, 0, 0.)],
 'cirrus': [L(8800, 9300, .46, .00050, 90e3, 9e3, 2.2e3, .75, .16, 12e3, 30e3, 0.)],
 'streets': [L(8800, 9300, .40, .00040, 90e3, 9e3, 2.2e3, .75, .16, 12e3, 30e3, 0.), L(2600, 2950, .22, .030, 52e3, 3.0e3, .7e3, .6, .28, 9e3, 31e3, 1.6)],
 'floc': [L(8800, 9300, .36, .00040, 90e3, 9e3, 2.2e3, .75, .16, 2e3, 10e3, 0.), L(4200, 4520, .34, .020, 60e3, 1.7e3, .45e3, .7, .55, 9e3, 3e3, 1.3), L(1700, 2100, .20, .030, 44e3, 4.0e3, .9e3, .5, .25, 2e3, 14e3, 2.)]}
o = []
for k, l in V.items(): im, A_ = S.render(k, az, el, sun, l, sunC=(34., 15., 5.6), ambT=None); o.append(film.develop(im * .2 * .42, -.4, g=.006))
film.save('/tmp/skies.jpg', np.vstack([np.hstack(o[:2]), np.hstack(o[2:])]))

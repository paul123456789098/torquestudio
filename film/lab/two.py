from comp import *
k=float(sys.argv[1]); a=float(sys.argv[2]); o=[]
for p in sys.argv[3:]: L=layers(p); o.append(film.agx((L['sky']*a+L['sun'])*k, slope=(1.06,1.02,.98), power=(1.25,)*3, sat=1.3))
w=min(q.shape[1] for q in o); film.save('/tmp/a.jpg',np.vstack([q[:,:w] for q in o]))

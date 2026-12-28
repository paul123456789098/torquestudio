from comp import *
import glob
o=[]
for p in sys.argv[1:]:
    a=layers(p); x=(a['sky']*.8+a['sun']*1.35)*3.2; o.append(film.develop(x,0,v=.0,g=.004,look=dict(slope=(1.06,1.02,.98),offset=(-.018,-.008,.004),power=(1.25,)*3,sat=1.3)))
w=min(q.shape[1] for q in o); film.save("/tmp/a.jpg",np.vstack([q[:,:w] for q in o]))

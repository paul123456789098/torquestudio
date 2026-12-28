from comp import *
p = sys.argv[1]; L = layers(p); k = [q for q in L if q != 'a']; ims = [film.agx(L[q] * float(sys.argv[2] if len(sys.argv) > 2 else 4.)) for q in k]; print(k, [L[q].mean() for q in k]); film.save('/tmp/peek.jpg', np.vstack(ims))

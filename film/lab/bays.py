import sys; sys.path[:0]=['/home/claude/og/film/lab']
import exr,film,numpy as np,cv2,os
EV={6:1.75,7:1.25,8:.75,9:.42,10:.28,11:.25,12:.3,13:.3,14:.25,15:.35,16:.45,17:.70,18:1.05,19:1.75,20:1.3,21:1.2,22:1.4,23:1.4,0:1.6,1:1.6,2:1.4,3:1.6,4:1.8,5:1.2}
ids=[int(a) for a in sys.argv[1].split(',')]; X=[]
for i in ids:
    h=(6+i)%24; c=exr.rgb(exr.read('/home/claude/og/film/out/bay%d_0.exr'%i),'Combined'); x=film.grain(film.develop(film.lens(c*2**EV[h])),amt=.6); X.append(x)
n=int(sys.argv[2]) if len(sys.argv)>2 else 3
while len(X)%n: X.append(np.zeros_like(X[0]))
film.write('/home/claude/og/film/out/look.jpg',np.vstack([np.hstack(X[i:i+n]) for i in range(0,len(X),n)]),90)

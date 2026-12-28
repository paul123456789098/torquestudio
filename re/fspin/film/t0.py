import sys,os,time
SRC=os.path.abspath('hero.py'); exec(compile(open('hero.py').read(),'hero.py','exec'))
sc=reset(False,48); build(); lights(); c=camera(yaw=30.,dist=3.7,h=.9,tgt=(-.42,0,.40),lens=44.)
t=time.time(); render('/tmp/t0.jpg',640,350,0.); print('took',time.time()-t)

import sys; sys.argv=['x']; from sh import *; import sh, time
T=time.time(); S=Shelf(dict(spp=8,rx=480,ry=262,gpu=False,q=.5)); D='/home/claude/work/film/out/t3/'; os.makedirs(D,exist_ok=True); print('>> set',time.time()-T)
for i,a in enumerate((dict(d=5.8,h=.62,mm=60,f=1.8,sx=-.215,sy=.05),dict(d=4.6,h=.50,mm=48,f=1.8,sx=-.215,sy=.07),dict(d=5.8,h=1.05,mm=60,f=2.4,sx=-.215,sy=.02),dict(d=7.6,h=.55,mm=80,f=1.8,sx=-.21,sy=.05))):
    sh.A0.update(a); frame(S,6); S.shot(D+f'{i:04d}.exr'); print('>>',i,time.time()-T)

import sys; sys.argv=['x']; exec(open('tex.py').read().split("if __name__")[0])
for i,n in enumerate(('thor','baker','orient','kattegat','flamingo','everest','robots','hummer')):
    aged(SP+f'gen/pl/{n}.svg',2700,60.,f'pl{i}.jpg',seed=20+i*13,pin=.35,scr=14)
r=np.random.default_rng(5); W_,H_=60.,44.; w=1024; h=int(w*H_/W_); X,Y=np.meshgrid((np.arange(w)+.5)*W_/w,(np.arange(h)+.5)*H_/h); f=np.zeros((h,w),np.float32)
for y in (6.6,16.8,27.2,37.6):
    for x in (6,18,30,42,54): f+=r.uniform(.8,1.12)/(1+((X-x-r.normal(0,.6))**2+(Y-y-r.normal(0,.6))**2)/16)**1.3
f=.34+.66*f/f.mean()*.78; cv2.imwrite(T+'pl_lf.png',np.clip(f/1.6*255,0,255).astype(np.uint8)); print(f.min(),f.max())

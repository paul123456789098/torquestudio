import sys,glob; sys.path.insert(0,'/home/claude/work/film')
import grade,cv2,numpy as np
TG=dict(gold=.060,noon=.085,blue=.030,night=.030,leaf=.055,rain=.030,snow=.14,snowsun=.11,snownight=.050,dawn=.045,left=.030,grey=.07,high=.075)
SEQL='gold blue noon leaf night snow dawn noon rain gold snownight high blue leaf left snowsun noon gold rain night high snow blue dawn leaf noon left gold snownight high rain blue snowsun noon dawn gold'.split()
if __name__=='__main__':
    ims=[]
    for p in sorted(glob.glob('/home/claude/work/film/out/c_*.exr')):
        x=grade.load(p); f=int(p[-8:-4]); ev=np.log2(TG[SEQL[f]]/x.mean()); print(f,SEQL[f],round(float(ev),2)); y=grade.film(x,ev,grain=.35); ims.append((y[:,:,::-1]*255).astype('uint8'))
    while len(ims)%2: ims.append(np.zeros_like(ims[0]))
    cv2.imwrite('/home/claude/work/film/out/v.jpg',np.vstack([np.hstack(ims[i:i+2]) for i in range(0,len(ims),2)]),[1,88])

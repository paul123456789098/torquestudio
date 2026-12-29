# the windows of the side walls step back: they stand right behind the headlines. Baked into the moonlight of every hall picture, edges included
import sys,json,numpy as np,cv2,os
sys.path.insert(0,'/home/claude/work/film')
import pack; from pack import *
def mask(src,z):
    J=json.load(open(OUT+src+'.json')); H,W=z.shape; f=J['lens']/J['sensor']; M=np.array(J['mat'],np.float32); sx,sy=J['shift']; py,px=np.mgrid[0:H,0:W].astype(np.float32); x=((px+.5)/W-.5+sx)/f; y=((.5-(py+.5)/H)*H/W+sy)/f; w=lambda k:(M[k,0]*x*z+M[k,1]*y*z-M[k,2]*z+M[k,3])/10
    s=lambda a,b,v:(lambda t:t*t*(3-2*t))(np.clip((v-a)/(b-a),0,1)); return s(11.6,12.8,-w(0))*s(8.6,10.,w(2))
def run(names):
    X=json.load(open(AS+'index.json')); S=shots()
    for n in names:
        src=S[n][0]; L=parts(src); a=L['night']; Z=zparts(src+'_z')['Depth']; z=np.minimum(Z.reshape(Z.shape[:2]),1e5).astype(np.float32); m=mask(src,z); m=cv2.resize(m,(a.shape[1],a.shape[0]),interpolation=cv2.INTER_LINEAR) if m.shape!=a.shape[:2] else m
        m=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7))); m=cv2.GaussianBlur(m,(0,0),.8); a=a*(1-.82*m[...,None]); g=gain(a,8.); X[n]['gain']['0']=1/g; X[n]['t'][0]=put(f'{n}_0',a,g,CR); print(n,src,round(float(m.mean()),4),flush=True)
    for n,j in JOBS: j.result()
    json.dump(X,open(AS+'index.json','w'))
if __name__=='__main__': run(sys.argv[1:])

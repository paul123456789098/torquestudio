# where the camera stands in every frame of every reel, for the browser
import sys,os,json,math
W=sys.argv[sys.argv.index('--')+1]; sys.argv=['x','--','W=2048','H=1120']; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
src=open(f'{H}/film_{W}.py').read()
if W=='b': line=[l for l in src.split('\n') if l.startswith('def setcam')][0]; src=src.split("LIST=[int(q)")[0]+'\n'+line+'\n'; R=range(0,523)
if W=='d': src=src.split("LIST=[int(q)")[0]; R=range(0,138)
if W=='e': src=src.split("reel(s,P,cam")[0]; R=range(0,74)
g={'__file__':f'{H}/film_{W}.py','__name__':'__main__'}; exec(compile(src,f'film_{W}','exec'),g)
import bpy,numpy as np
out=[]; cam=g['cam']
if W=='e': setcam=lambda f:g['aim'](cam,g['path'](g['keys'](f),f),shake=g['hand'](f,.35,7))
else: setcam=g['setcam']
for f in R:
    setcam(f); q=cam.rotation_quaternion; l=cam.location; out.append([round(v,5) for v in (*l,q.x,q.y,q.z,q.w,cam.data.lens)])
ex={}
if W=='e': ex['balls']=[[round(g['rx'](k,f),4) for k in range(6)] for f in R]
if W=='d': ex['ball']=[round(float(g['ball_x'](f)),4) for f in R]; ex['light']=[[round(float(v),3) for v in g['light_at'](f)] for f in R]
json.dump(dict(f0=R[0],cam=out,**ex),open(f'{H}/out/cam_{W}.json','w')); print('CAMS',W,len(out),out[0])

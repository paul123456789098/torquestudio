# sunlight through a glass clover held flat over the stone: what falls on the marble at several heights
import sys,numpy as np,cv2,math,time
from t4light import light
SIG=[1.5,.62,.05]
if __name__=='__main__':
    O=[]
    for u in [float(x) for x in sys.argv[2:]]:
        t=time.time(); el=float(sys.argv[1]); F=light(1.,-48,el,u,0,0,0,0,SIG,5_000_000); s=math.sin(math.radians(el)); # the sun moves the pattern aside, bring it back under the leaf
        k=u/math.tan(math.radians(el)); a=math.radians(-48); dx,dy=-math.sin(a)*k,-math.cos(a)*k; M=np.float32([[1,0,-dx/.025],[0,1,-dy/.025]]); G=cv2.warpAffine(F/s,M,(880,880),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=(1,1,1)); np.save(f'/tmp/hov_{u}.npy',G.astype(np.float16)); print(u,G.max(),np.median(G),round(time.time()-t,1),flush=True); O.append(cv2.resize((np.clip((G[::-1]*.42)**(1/2.2),0,1)[...,::-1]*255).astype(np.uint8)[140:780,140:780],(640,640)))
    cv2.imwrite('/tmp/v.jpg',np.vstack([np.hstack(O[i:i+3]) for i in range(0,len(O),3)]),[1,90])

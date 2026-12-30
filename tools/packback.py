# the backdrop: the studio as a lens focused on the wheel sees it, a disc of 4.8 pixels over the sharp panorama
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.environ['OPENCV_IO_ENABLE_OPENEXR']='1'
import numpy as np, cv2
def backdrop(p=ROOT+'/bakes/back3.exr',K=6.,r=4.8):
    try: a=cv2.imread(p,cv2.IMREAD_UNCHANGED)[...,:3][...,::-1].astype(np.float32)
    except Exception:
        import OpenEXR; c=OpenEXR.File(p).channels(); a=(c['RGB'].pixels if 'RGB' in c else c['RGBA'].pixels[...,:3]).astype(np.float32)
    n=int(np.ceil(r))+1; y,x=np.mgrid[-n:n+1,-n:n+1]; k=np.clip(r+.5-np.hypot(x,y),0,1).astype(np.float32)
    return (np.clip(cv2.filter2D(a[::-1],-1,k/k.sum())/K,0,1)**(1/2.6)*255+.5).astype(np.uint8)[...,::-1]
if __name__=='__main__': f=ROOT+'/web/data/tex/back.webp'; cv2.imwrite(f,backdrop(),[cv2.IMWRITE_WEBP_QUALITY,98]); print(os.path.getsize(f)//1024,'KB')

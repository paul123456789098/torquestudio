# the lens of the page, in numpy: from light to a picture. python3 look.py in.exr out.jpg [exposure] [width]
import sys,numpy as np,cv2; sys.path.insert(0,'/home/claude/og/film/lab'); import exr
def grade(c,E=1.,warm=(1,1,1),sat=1.06,con=.12,bloom=.05):
    c=np.maximum(np.nan_to_num(c).astype(np.float32),0)*E; h,w=c.shape[:2]
    b=cv2.GaussianBlur(np.minimum(c,40),(0,0),w*.010); b2=cv2.GaussianBlur(cv2.resize(b,(w//4,h//4)),(0,0),w*.008); b2=cv2.resize(b2,(w,h)); c=c+bloom*(b-c*.7)+bloom*.6*(b2-c*.4); c=np.maximum(c,0)*np.array(warm,np.float32)
    M=np.array([[.930,.052,.018],[.032,.935,.033],[.014,.060,.926]],np.float32); c=c@M.T; l=(c@np.array([.2126,.7152,.0722],np.float32))[...,None]; c=np.maximum(l+(c-l)*sat*1.08,0)
    x=c*.88; c=np.clip((x*(2.51*x+.06))/(x*(2.43*x+.60)+.14),0,1); c=c*(1-con)+c*c*(3-2*c)*con; return c
def save(fn,c,q=92): cv2.imwrite(fn,(np.clip(c,0,1)[...,::-1]*255+.5).astype(np.uint8),[1,q])
def auto(c,k=.42): l=np.maximum(c@np.array([.2126,.7152,.0722],np.float32),1e-4); return float(k/np.exp(np.log(np.clip(l,1e-3,6)).mean()))
if __name__=='__main__':
    e=exr.read(sys.argv[1]); c=exr.rgb(e,'Combined'); E=float(sys.argv[3]) if len(sys.argv)>3 else 0; E=E or auto(c); print('exposure %.3f'%E,c.shape); save(sys.argv[2],grade(c,E))

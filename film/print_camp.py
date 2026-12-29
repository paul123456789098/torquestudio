"""the campaign film gets the same print as the other shots: a thin white rim turns into light that spreads a little in the lens and in the film base"""
import cv2,numpy as np
E=lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))
def pr(a,k=1.):
    x=(a.astype(np.float32)/255)**2; L=x@np.array([.25,.65,.10],np.float32); op=cv2.morphologyEx(L,cv2.MORPH_OPEN,E(4)); thin=np.clip((L-op-.10)/.35,0,1)            # what is bright and thin
    g=cv2.GaussianBlur(L,(0,0),14); dark=np.clip(1-g/.10,0,1); thin=cv2.GaussianBlur(thin*(.35+.65*dark),(0,0),.7)                                                      # and stands against the dark
    t=(thin*k)[...,None]; rim=x*t; x=x-rim+cv2.GaussianBlur(rim,(0,0),1.9)*.92+cv2.GaussianBlur(rim,(0,0),5.)*.40                                                         # the rim is light, not a line: it has a slope
    hi=np.maximum(L-.30,0)*(.25+.75*thin); s=cv2.GaussianBlur(hi,(0,0),10)*.6+cv2.GaussianBlur(hi,(0,0),32)*.4; x=x+k*s[...,None]*np.array([1.,.58,.40],np.float32)*.7
    return (np.sqrt(np.clip(x,0,1))*255+.5).astype(np.uint8)
if __name__=='__main__':
    O=[]
    for f,b in(('campa_fr/a100.jpg',(560,480,1160,840)),('campa_fr/a146.jpg',(300,480,900,840)),('camp_fr/c080.jpg',(900,300,1500,660))):
        i=cv2.imread('/home/claude/work/'+f); 
        if i is None: i=cv2.imread('/home/claude/work/campa_fr/a145.jpg')
        o=pr(i[...,::-1])[...,::-1]; x0,y0,x1,y1=b; O.append(np.hstack([cv2.resize(q[y0:y1,x0:x1],None,fx=1.7,fy=1.7,interpolation=cv2.INTER_CUBIC) for q in(i,o)]))
    cv2.imwrite('/home/claude/work/prev/pr.jpg',np.vstack(O),[1,93])

# make.py [k,k,...]   writes out/c###.png a###.png for every moment of the reel
import sys,os,time,cv2,numpy as np; sys.path.insert(0,'/home/claude/work/hero2'); from cutout import *
os.makedirs(D+'out',exist_ok=True); HEAD=(830,250,1090,540); COAT=(800,800,1120,1040); lay={}
def bodies(k0,near,far,hands):
    """near: the picture with the hands, far: the one without. returns hands, the body without them as it is near, the body far, how far that has to be shifted"""
    A=frame(near); Z=frame(far); A=gap(A) if near==36 else A; h=align(Z,A,HEAD); j=align(Z,A,COAT); print('body',near,far,'head',[round(float(v),3) for v in h],'coat',[round(float(v),3) for v in j],flush=True); sh=(-h[0],-h[1],-j[0],-j[1]); Za=bend(Z,sh,1.); L=hands(A,Za); m=np.clip(cv2.GaussianBlur(cv2.dilate((L[1]>.02).astype('f4'),el(33)),(0,0),4)*1.15,0,1); return L,A,m,Z,sh
def bend(L,sh,k):
    """the head moves on its own, the coat hardly at all, the neck lies between"""
    hx,hy,jx,jy=[v*k for v in sh]; w=1-sm(640,775,Y)[:,None]; w=np.repeat(w,W,1).astype('f4'); mx=X.repeat(H,0)-(hx*w+jx*(1-w)); my=Y[:,None].repeat(W,1)-(hy*w+jy*(1-w)); q=lambda i: cv2.remap(i,mx.astype('f4'),my.astype('f4'),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); return q(L[0]),np.clip(q(L[1]),0,1)
def mix(A,m,Z,w): q=(w+(1-w)*m)[...,None]; pa=A[0]*A[1][...,None]*(1-q)+Z[0]*Z[1][...,None]*q; a=A[1]*(1-q[...,0])+Z[1]*q[...,0]; return pa/np.maximum(a,1e-3)[...,None],a
def gap(q):
    """a corner between hand and collar where the wall was taken for skin"""
    fg,a=q; w=poly([(720,737),(747,731),(777,717),(790,727),(758,760),(721,762)],.8)*sm(92,128,fg.mean(2)); return fg,a*(1-np.clip(w*1.2,0,1))
def turn(L,dx,dy,deg,c):
    M=cv2.getRotationMatrix2D(c,deg,1.); M[0,2]+=dx; M[1,2]+=dy; p=cv2.warpAffine(L[0]*L[1][...,None],M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT); a=cv2.warpAffine(L[1],M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT); return p/np.maximum(a,1e-3)[...,None],np.clip(a,0,1)
def low(L):
    """below the edge of the picture the arm goes on: its last rows are repeated"""
    return L
def get(k):
    if 212<=k<256:
        if 1 not in lay: lay[1]=bodies(212,79,90,hands79)
        L,A,m,Z,sh=lay[1]; x=k-212; u=sm(0,44,x); B=mix(A,m,bend(Z,sh,float(1-u)),float(sm(0,13,x))); py=2*x+.383*x*x; v=2+.766*x
        for s in(-1,1):
            h=np.clip((960-X)*-s/2+.5,0,1); Q=(L[0],L[1]*h); Q=turn(Q,s*.13*py,py,-s*11*py/800,(960+s*330,800)); B=over(blur(Q,s*.13*v*.6,v*.6),B)
        return B
    if 42<=k<102:
        if 2 not in lay: lay[2]=bodies(102,36,21,hands36)
        L,A,m,Z,sh=lay[2]; x=102-k; u=sm(0,60,x); B=mix(A,m,bend(Z,sh,float(1-u)),float(sm(0,16,x))); 
        if k==42: return Z
        py=6.5*x+.0842*x*x; v=6.5+.1684*x; return over(blur(turn(L,0,py,0,(960,540)),0,v*.6),B)
    return gap(seq(k)) if 102<=k<=104 else seq(k)
if __name__=='__main__':
    t=time.time(); ks=[int(x) for x in sys.argv[1].split(',')] if len(sys.argv)>1 and sys.argv[1]!='all' else range(281); part=[int(x) for x in sys.argv[2].split('/')] if len(sys.argv)>2 else (0,1)
    for k in ks:
        if k%part[1]!=part[0]: continue
        c,a=finish(*get(k)); cv2.imwrite(D+f'out/c{k:03d}.png',c,[cv2.IMWRITE_PNG_COMPRESSION,1]); cv2.imwrite(D+f'out/a{k:03d}.png',a,[cv2.IMWRITE_PNG_COMPRESSION,1])
        if k%20==0: print(k,round(time.time()-t),flush=True)

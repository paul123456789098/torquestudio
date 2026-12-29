"""the haze of the still life taken apart: what lies behind the things (soft, with no outline of theirs left in it) and what lies in front of each of them.
Then the haze follows the focus: a thing that is out of focus has no sharp shadow in the air any more.   fog_still.py <src> <tag>"""
import sys; import pack_still as S; from pack import *
src,tag=sys.argv[1],sys.argv[2]; S.tag=tag; M=46; N=128; ORD=['n','k','c','r']
def fill(a,v):
    """carry what is known into what is not, coarse to fine"""
    L=[(a*v[...,None],v)]
    while min(L[-1][1].shape)>3:
        c,m=L[-1]; s=((m.shape[1]+1)//2,(m.shape[0]+1)//2); c=cv2.resize(cv2.GaussianBlur(c,(0,0),1.2),s,interpolation=cv2.INTER_AREA); m=cv2.resize(cv2.GaussianBlur(m,(0,0),1.2),s,interpolation=cv2.INTER_AREA); k=np.clip(m*3,0,1); L.append((c/np.maximum(m,1e-6)[...,None]*k[...,None],k))
    o=L[-1][0]/np.maximum(L[-1][1],1e-6)[...,None]
    for c,m in L[-2::-1]: o=c+cv2.resize(o,(m.shape[1],m.shape[0]),interpolation=cv2.INTER_CUBIC)*(1-m[...,None])
    return np.maximum(o,0)
if __name__=='__main__':
    A=cleaned(src+'_air.exr'); G=[k for k in A if k!='_z']; R=json.load(open(OUT+tag+'.json')); h,w=A[G[0]].shape[:2]; p=R['plate']; kx=w/(p[2]-p[0]); ky=h/(p[3]-p[1]); al={}
    for n in ORD:
        a=np.asarray(Image.open(f'{OUT}{tag}_{n}a.avif').convert('L')).astype(np.float32)/255; b=R['lay'][n]['box']; sx=(b[2]-b[0])*w/a.shape[1]; sy=(b[3]-b[1])*h/a.shape[0]; a=cv2.GaussianBlur(a,(0,0),.5/sx); al[n]=cv2.warpAffine(a,np.array([[sx,0,b[0]*w+.5*sx-.5],[0,sy,b[1]*h+.5*sy-.5]],np.float32),(w,h),flags=cv2.INTER_LINEAR)
    E=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1)); U=np.max([al[n] for n in ORD],0); vb=1-(cv2.dilate((U>.02).astype(np.uint8),E(5))).astype(np.float32); B={g:cv2.GaussianBlur(fill(np.maximum(A[g],0),vb),(0,0),7.) for g in G}; near=np.zeros((h,w),np.uint8); at=np.zeros; C={g:np.zeros((2*N,2*N,3),np.float32) for g in G}; cells={}; F={}
    for i,n in enumerate(ORD):
        v=cv2.erode((al[n]>.98).astype(np.uint8),E(4))*(1-cv2.dilate(near,E(5))); near=np.maximum(near,(al[n]>.02).astype(np.uint8)); b=R['lay'][n]['box']; x0,y0,x1,y1=b[0]*w-M*kx,b[1]*h-M*ky,b[2]*w+M*kx,b[3]*h+M*ky; cx,cy=i%2*N,i//2*N; cells[n]=[cx/(2*N),cy/(2*N),.5,.5]; T=np.array([[(x1-x0)/N,0,x0+.5*(x1-x0)/N-.5],[0,(y1-y0)/N,y0+.5*(y1-y0)/N-.5]],np.float32)
        for g in G:
            f=cv2.GaussianBlur(fill(np.maximum(A[g],0),v.astype(np.float32)),(0,0),9.); F[n,g]=f; C[g][cy:cy+N,cx:cx+N]=cv2.warpAffine(f,T,(N,N),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
    for g in G:       # put together again it has to be the same haze
        o=B[g].copy()
        for n in ORD[::-1]: o=o*(1-al[n][...,None])+F[n,g]*al[n][...,None]
        print(g,'mean',round(float(A[g].mean()),5),'again',round(float(o.mean()),5),'median error',round(float(np.median(np.abs(o-np.maximum(A[g],0)))/max(A[g].mean(),1e-9)),3))
    q=lambda D:{g:cv2.resize(D[g],(480,int(round(480*h/w))),interpolation=cv2.INTER_AREA) for g in G}
    W=dict(B=.95,P=.34,R=.30,K=.10,O0=.62,O1=.075,O2=.075,O3=.075); sh=lambda D:sum(np.maximum(D[g],0)*W[g] for g in G); t=np.percentile(sh(A),99.8); im=lambda a:Image.fromarray((np.clip(a/t,0,1)**(1/2.2)*255).astype(np.uint8)); im(sh(B)).save('/tmp/fog_b.png'); im(cv2.resize(sh(C),(768,768))).save('/tmp/fog_c.png'); o=sh(B)
    for n in ORD[::-1]: o=o*(1-al[n][...,None])+sum(F[n,g]*W[g] for g in G)*al[n][...,None]
    im(o).save('/tmp/fog_o.png')
    for f in os.listdir(OUT):
        if f.startswith(tag+'_f'): os.remove(OUT+f)
    R['lay']['f']=S.layer(q(B),G,'f',74,2e-5,ts=.5); R['lay']['g']=S.layer(C,G,'g',80,2e-5,ts=.5); R['lay']['g']['at']=cells; json.dump(R,open(OUT+tag+'.json','w')); print({k:round(v/1e3) for k,v in S.tot.items()},'KB')

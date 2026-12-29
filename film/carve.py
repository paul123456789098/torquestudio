"""a heart coming out of a stack of whole medical volumes. every leaf is its own sheet.
plan axes x right, z to the viewer; blender (x,-z,y). output npz: V,T,U, per vertex leaf hash, kind (0 top 1 rim 2 under 3 board rim 4 board top 5 board under 6 trimmed rim), volume, gathering hash"""
import sys,time,numpy as np,triangle
from multiprocessing import Pool
sys.path.insert(0,'/home/claude/vera/v1/tools'); sys.path.insert(0,'/home/claude/film')
from sheets import hash2,vnoise,fbm,resample,area,holept
from skimage.measure import find_contours
from scipy.spatial import cKDTree
TB=.26; GATH=8
#        thick leaf   width depth  turn   shift
VOL=[dict(t=3.62,tl=.0135,W=21.4,D=15.4,r=.6,o=(0.,0.)),dict(t=2.86,tl=.0120,W=20.3,D=14.6,r=-2.4,o=(-.5,-.3)),dict(t=3.34,tl=.0142,W=19.2,D=14.9,r=1.7,o=(-.9,-.2)),
     dict(t=2.52,tl=.0118,W=18.,D=13.,r=-1.2,o=(0,0)),dict(t=3.44,tl=.0130,W=18.,D=13.,r=2.,o=(0,0)),dict(t=2.9,tl=.0125,W=18.,D=13.,r=-3.,o=(0,0))]
ORG=dict(heart=(.932,-7.02,1.35,(.3,-.2,1.22,2.25)),lungs=(.92,-7.15,2.0,(0,-.2,1.75,3.0)),brain=(1.05,-7.6,1.7,(0,-.4,1.15,2.7)),kidneys=(1.05,-6.75,1.9,(0,-.2,1.9,2.4)),gut=(1.03,-7.62,1.6,(0,-.2,1.45,3.1)))
NAME=sys.argv[1] if __name__=='__main__' and len(sys.argv)>1 else 'heart'; SC,Y0,HY,BOWL=ORG[NAME]
X0,X1,Z0,Z1,H_=-11.6,11.6,-8.7,8.7,.036
class Pile:
    def __init__(s,vol,seed=3):
        s.vol=vol; s.y=[]; y=0
        for k,v in enumerate(vol): v['y']=y; y+=v['t']; v['n']=int(round((v['t']-2*TB)/v['tl'])); v['tl']=(v['t']-2*TB)/v['n']; v['k']=k
        s.H=y; s.seed=seed; s.L=[]
        for v in range(len(vol)): s.L.append((v,-1)); s.L+=[(v,i) for i in range(vol[v]['n'])]; s.L.append((v,vol[v]['n']))
    def ynom(s): return np.array([s.vol[v]['y']+(0. if i<0 else TB+i*s.vol[v]['tl'] if i<s.vol[v]['n'] else s.vol[v]['t']-TB) for v,i in s.L])
    def base(s,v,x,z):
        """nominal heights of leaf bottoms of volume v: gatherings lie loose, leaves are cockled"""
        q=s.vol[v]; n=q['n']; W=np.empty((n,len(x)))
        for i in range(n):
            w=1+.25*vnoise(x*.35+i*3.1,z*.35-i*1.7,s.seed+v*7)
            if (i+1)%GATH==0: w=w+.25+np.maximum(0,fbm(x*.15+v*5.2,z*.15+i*.77,s.seed+i*13+v*977,3)-.50)*(24 if (i//GATH)%3==0 else 11)
            W[i]=w
        C=np.vstack([np.zeros((1,len(x))),np.cumsum(W,0)]); return q['y']+TB+C/C[-1]*(q['t']-2*TB)
def rect(v,x,z):
    c,s=np.cos(np.radians(v['r'])),np.sin(np.radians(v['r'])); X=x-v['o'][0]; Z=z-v['o'][1]; X,Z=X*c-Z*s,X*s+Z*c; dx,dz=np.abs(X)-v['W']/2,np.abs(Z)-v['D']/2
    return np.minimum(np.maximum(dx,dz),0)+np.hypot(np.maximum(dx,0),np.maximum(dz,0))
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def ground(x,z):
    """how high the untouched stack still stands around the heart: the lowest volume is whole but for a hollow, a corner of the second is left"""
    n=fbm(x*.33+3,z*.33+9,61,4)-.5; m=fbm(x*1.1,z*1.1,67,3)-.5; d=np.hypot((x-BOWL[0])/BOWL[2],(z-BOWL[1])); bowl=3.49-2.5*np.exp(-np.maximum(0,d-BOWL[3]+n*1.5)**2/2.6)
    k=ss(.2,3.6,-x*.80-z*.74+n*3.6-2.3+.8*np.sin(x*.9+z*.6)); r=ss(5.4,8.2,x*.72-z*.78+n*3.0); cl=np.maximum(k*2.86,r*2.05); return bowl+cl+m*.5*np.maximum(ss(.25,1.2,3.49-bowl),ss(.1,.6,cl)*ss(.05,.5,2.86-cl))
def thin(q,Q):
    """points on the trimmed straight edges are thinned out"""
    t=rect(q,Q[:,0],Q[:,1])>-.02; k=np.arange(len(Q))%7==0; keep=~t|k|~np.roll(t,1)|~np.roll(t,-1); return Q[keep] if keep.sum()>12 else Q
def cut(args):
    """outlines for a run of leaves"""
    a,b=args; pile=PILE; org=HEART; Y=pile.ynom()[a:b]; hh=H_/SC; F,xs,zs=org.slices((Y-HY+.006)/SC+Y0,X0/SC,X1/SC,Z0/SC,Z1/SC,hh); xs=xs*SC; zs=zs*SC; X,Z=np.meshgrid(xs,zs); out=[]; mk=[]
    # the heart is turned a little: slices are taken in its own frame, so turn the frame of the stack instead
    G=ground(X,Z); rng=None
    for k,(y,f) in enumerate(zip(Y,F)):
        i=a+k; v,l=pile.L[i]; q=pile.vol[v]; bd=l<0 or l>=q['n']; f=f*SC; fr=rect(q,X,Z); gr=(y-G)*.72; ft=np.maximum(fr,gr); kk=.55; h=np.clip(.5+.5*(ft-f)/kk,0,1); g0=ft*(1-h)+f*h-kk*h*(1-h)
        near=np.abs(g0)<.6; m=np.zeros_like(g0); xx,zz=X[near],Z[near]; trim=(fr[near]>gr[near]-.05)&(fr[near]<f[near]); w=np.where(trim,.0,1.); hw=np.clip((ft[near]-f[near])/1.2,0,1)  # 1 on the heart, 0 on the block
        fac=np.abs(((xx*.83+zz*.55+y*.9+.35*np.sin(y*1.7))*1.05)%1-.5)*.06+np.abs(((xx*-.42+zz*.9-y*.7+.3*np.sin(y*1.1+2))*.83)%1-.5)*.055
        m[near]=w*((fac-.028)*(1.5-.75*hw)+(.055-.02*hw)*(fbm(xx*.9+y*.8,zz*.9-y*.6,11,3)-.5)+(.05-.025*hw)*(fbm(xx*3.1+y*2.2,zz*3.1,23,2)-.5))
        g=g0+m-(.07 if bd else 0.)
        if bd: g=np.where((fr>gr-.05)&(fr<f),g0,g)
        if l<0 and v>0: g=np.where(ft<f,np.maximum(fr,gr*3.)+m*.6,g0)
        mk.append((g[3::7,3::7]<0)); polys=[]
        for C in find_contours(g,0.):
            if len(C)<8: continue
            closed=np.linalg.norm(C[0]-C[-1])<1.5
            if not closed: continue
            P=np.stack([xs[0]+C[:-1,1]*H_,zs[0]+C[:-1,0]*H_],1); P=(np.roll(P,1,0)+2*P+np.roll(P,-1,0))/4; ar=area(P)
            if abs(ar)<(.05 if NAME=='brain' else .012): continue
            Q,t,Lp=resample(P,(.14 if NAME=='brain' else .075) if not bd else .10); Q=thin(q,Q); nx=np.roll(Q,-1,0)-np.roll(Q,1,0); nx=np.stack([nx[:,1],-nx[:,0]],1); nx/=np.linalg.norm(nx,axis=1,keepdims=True)+1e-9; nx*=np.sign(ar)
            tr=(rect(q,Q[:,0],Q[:,1])>-.04)
            if not bd:
                gi=l//GATH; qx,qz=Q[:,0],Q[:,1]; s1=vnoise(qx*.45+i/4.7,qz*.45+v*3.3,71)-.5; s2=vnoise(qx*.32+i/15.,qz*.32-v*7.1,73)-.5; s3=vnoise(qx*.25-i/52.,qz*.25+v*1.9,79)-.5
                o=.030*s1+.046*s2+.05*s3+.020*(hash2(np.int64(gi),np.int64(v),5)-.5)+.011*(vnoise(qx*1.6+i*.37,qz*1.6-i*.21,31)-.5)+.010*(vnoise(qx*8+i*7.7,qz*8+i*3.3,37)-.5)
                rub=np.maximum(0,fbm(qx*.8+gi*2.3,qz*.8+v*3.1,41,3)-.60)*.55*vnoise(qx*5+i*5.1,qz*5-i*2.7,43); torn=np.maximum(0,vnoise(qx*.55+i*9.1,qz*.55-i*4.7,53)-.86)*1.1*fbm(qx*4+i,qz*4,59,2)
                o=np.where(tr,.10*o+.004*(hash2(np.int64(i),np.int64(v),15)-.5),o-rub-torn); Q=Q+nx*o[:,None]
            else: Q=Q+nx*np.where(tr,.0,.035*(fbm(Q[:,0]*2+i,Q[:,1]*2,47,4)-.5))[:,None]
            polys.append((ar,Q,tr))
        if polys: sg=np.sign(max(polys,key=lambda p:abs(p[0]))[0]); polys=[(p[0]*sg,p[1] if sg>0 else p[1][::-1],p[2] if sg>0 else p[2][::-1]) for p in polys]
        out.append(polys)
    return out,np.array(mk)
def loosen(pile,M,cs):
    """leaves with nothing on top of them open up"""
    E={}
    for v,q in enumerate(pile.vol):
        idx=[k for k,(vv,l) in enumerate(pile.L) if vv==v]; m=M[idx]; n=len(idx); P=np.zeros(m.shape[1:]); above=m[-1]*1.; W=np.zeros(m.shape,np.float32); P=np.where(m[-1],1.,0.)
        for i in range(n-2,-1,-1): W[i]=P; P=np.where(m[i],np.minimum(P+q['tl'],1.),0.)
        gz,gx=np.meshgrid(np.arange(m.shape[1])*cs,np.arange(m.shape[2])*cs,indexing='ij'); lift=np.zeros(m.shape,np.float32); cur=np.zeros(m.shape[1:])
        for i in range(1,n):
            nz=np.maximum(0,fbm(gx.ravel()*.5+v*3,gz.ravel()*.5+i*.13,301+v,3).reshape(gx.shape)-.36)*2.4; g=q['tl']*3.2*np.exp(-W[i-1]/.075)*nz*(.4+1.2*hash2(np.int64(i//3),np.int64(v),19)); cur=np.where(m[i-1],cur+g,0.); lift[i]=cur
        E[v]=lift
    return E
def bil(F,x,z,x0,z0,cs):
    a=np.clip((x-x0)/cs,0,F.shape[-1]-1.001); b=np.clip((z-z0)/cs,0,F.shape[-2]-1.001); i=a.astype(int); j=b.astype(int); fa=a-i; fb=b-j; return (F[...,j,i]*(1-fa)+F[...,j,i+1]*fa)*(1-fb)+(F[...,j+1,i]*(1-fa)+F[...,j+1,i+1]*fa)*fb
def build(pile,R,M,grid=.6):
    cs=H_*7; mx0,mz0=X0+3*H_,Z0+3*H_; E=loosen(pile,M,cs); Vs=[];Ts=[];Us=[];As=[];St=[];nv=nt=0; gx=np.arange(-12,12.01,grid); GX,GZ=np.meshgrid(gx,gx); GP=np.stack([GX.ravel()+.13*np.sin(GZ.ravel()*3),GZ.ravel()+.11*np.cos(GX.ravel()*2.7)],1); yn=pile.ynom()
    for v,q in enumerate(pile.vol):
        cell=.3; ax=np.arange(X0,X1+cell,cell); az=np.arange(Z0,Z1+cell,cell); AX,AZ=np.meshgrid(ax,az); B=pile.base(v,AX.ravel(),AZ.ravel()).reshape(q['n']+1,len(az),len(ax)).astype(np.float32)
        for k,(vv,l) in enumerate(pile.L):
            if vv!=v or not R[k]: continue
            polys=R[k]; bd=l<0 or l>=q['n']; rings=[p[1] for p in polys]; trs=[p[2] for p in polys]; P=np.vstack(rings); seg=[];o=0
            for r in rings: n=len(r); seg.append(np.stack([np.arange(n),(np.arange(n)+1)%n],1)+o); o+=n
            holes=[holept(p[1]) for p in polys if p[0]<0]; mn,mx=P.min(0),P.max(0); g=GP[(GP[:,0]>mn[0])&(GP[:,0]<mx[0])&(GP[:,1]>mn[1])&(GP[:,1]<mx[1])]
            if len(g): d,_=cKDTree(P).query(g); g=g[d>grid*.35]
            D=dict(vertices=np.vstack([P,g]),segments=np.vstack(seg))
            if holes: D['holes']=np.array(holes)
            T=triangle.triangulate(D,'pQ'); Q,tri=T['vertices'],T['triangles']; n=len(Q); x,z=Q[:,0],Q[:,1]; lid=hash2(np.int64(k),np.int64(9),3); gid=hash2(np.int64(max(l,0)//GATH),np.int64(v),77)
            if bd: y0=np.full(n,yn[k]); y1=y0+TB*.985
            else:
                lo=bil(B[l],x,z,X0,Z0,cell); hi=bil(B[l+1],x,z,X0,Z0,cell); lf=bil(E[v][l+1],x,z,mx0,mz0,cs); y0=lo+lf; y1=y0+np.minimum((hi-lo)*.93,q['tl']*.86)
            a,b,c=tri[:,0],tri[:,1],tri[:,2]; ccw=((x[b]-x[a])*(-z[c]+z[a])-(-z[b]+z[a])*(x[c]-x[a]))>0; tri=np.where(ccw[:,None],tri,tri[:,[0,2,1]]); u=np.stack([x,-z],1); top=np.stack([x,-z,y1],1); bot=np.stack([x,-z,y0],1); kt,kb=(4,5) if bd else (0,2)
            Vs+=[top,bot]; Us+=[u,u]; As+=[np.tile([lid,kt,v,gid],(n,1)),np.tile([lid,kb,v,gid],(n,1))]; Ts+=[tri+nv,tri[:,[0,2,1]]+nv+n]; m=2*len(tri); o=nv+2*n; w=0
            for r,tr in zip(rings,trs):
                L_=len(r); s=np.concatenate([[0],np.cumsum(np.linalg.norm(np.roll(r,-1,0)-r,axis=1))]); jj=np.arange(L_+1)%L_; Vs+=[top[w+jj],bot[w+jj]]; Us+=[np.stack([s,np.ones(L_+1)],1),np.stack([s,np.zeros(L_+1)],1)]
                ka=np.full(L_+1,3.) if bd else np.where(tr[jj],6.,1.); At=np.stack([np.full(L_+1,lid),ka,np.full(L_+1,v),np.full(L_+1,gid)],1); As+=[At,At]; p=o+np.arange(L_); Ts+=[np.stack([p,p+1,p+L_+2],1),np.stack([p,p+L_+2,p+L_+1],1)]; o+=2*(L_+1); w+=L_; m+=2*L_
            St.append((k,nt,m)); nt+=m; nv=o
    return [np.vstack(Vs).astype(np.float32),np.vstack(Ts).astype(np.int32),np.vstack(Us).astype(np.float32),np.vstack(As).astype(np.float32),np.array(St,np.int32)]
def pack(path,G):
    V,T,U,A,S=G; q=np.round(V*2048).astype(np.int32); dT=np.diff(T.ravel(),prepend=0).astype(np.int32); sp=lambda a:(a&0xffff).astype(np.uint16); by=lambda a:np.stack([(a&255).astype(np.uint8),(a>>8).astype(np.uint8)])
    dv=lambda a:by(sp(np.diff(a,prepend=0))); uq=np.round(U*512).astype(np.int32)
    np.savez_compressed(path,x=dv(q[:,0]),y=dv(q[:,1]),z=dv(q[:,2]),u=dv(uq[:,0]),v=dv(uq[:,1]),tl=by(sp(dT)),th=((dT>>16)&0xffff).astype(np.uint16),kind=A[:,1].astype(np.uint8),lid=np.round(A[:,0]*65535).astype(np.uint16),vol=A[:,2].astype(np.uint8),gid=np.round(A[:,3]*255).astype(np.uint8),S=S)
def unpack(path):
    f=np.load(path); un=lambda b:b[0].astype(np.int32)|(b[1].astype(np.int32)<<8); cs=lambda b:np.cumsum(un(b).astype(np.int64)); w=lambda a:((a+32768)%65536-32768); V=np.stack([w(cs(f[k])) for k in 'xyz'],1).astype(np.float32)/2048; V[:,2]=np.where(V[:,2]<-.5,V[:,2]+32,V[:,2]); U=np.stack([w(cs(f[k])) for k in 'uv'],1).astype(np.float32)/512
    d=(un(f['tl'])|(f['th'].astype(np.int64)<<16)); d=np.where(d>=2**31,d-2**32,d); T=np.cumsum(d).reshape(-1,3).astype(np.int32); A=np.stack([f['lid']/65535.,f['kind'],f['vol'],f['gid']/255.],1).astype(np.float32); return V,T,U,A
if __name__=='__main__':
    import importlib
    f={'heart':('heart','heart'),'lungs':('lungs','lungs'),'kidneys':('lungs','kidneys'),'brain':('brain','Brain'),'gut':('brain','Gut')}[NAME]; g=getattr(importlib.import_module(f[0]),f[1])
    t=time.time(); PILE=Pile(VOL)
    try: HEART=g(True)
    except TypeError: HEART=g()
    n=len(PILE.L); step=16; J=[(a,min(n,a+step)) for a in range(0,n,step)]
    with Pool(2) as p: res=p.map(cut,J,chunksize=1)
    R=[x for r in res for x in r[0]]; M=np.concatenate([r[1] for r in res]); print(NAME,'cut %.0fs'%(time.time()-t),flush=True)
    G=build(PILE,R,M); pack('/home/claude/film/geo/%s.npz'%('block' if NAME=='heart' else NAME),G); print('built %.0fs'%(time.time()-t),'verts',len(G[0]),'tris',len(G[1]),'leaves',len(G[4]),'top',G[0][:,2].max(),'x',G[0][:,0].min(),G[0][:,0].max(),flush=True)

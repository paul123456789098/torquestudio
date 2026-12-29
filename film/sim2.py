exec(open('/home/claude/work/film/sim.py').read()); import time
def seen(A,P,b,tol=.012):
    """is the point P (world) the thing that picture b shows there? A: which pixels ask"""
    st=fl.state(b); C=st['C']; d=P-C[9:12]; u=d@C[0:3]; v=d@C[3:6]; w=-(d@C[6:9]); w=np.maximum(w,1e-3); px=fl.W/2+u*st['fx']/w; py=fl.H/2-v*st['fx']/w; Z=st['Z']; ix=np.clip(px,0,fl.W-1).astype(int); iy=np.clip(py,0,fl.H-1).astype(int); q=np.minimum(Z[iy,ix],1e6); ins=(px>=0)&(py>=0)&(px<fl.W)&(py<fl.H); return ins&(w<=q*(1+tol)+.02)
def world(f,to):
    """where the things seen at f stand at the moment to"""
    A,Bs=fl.state(f),fl.state(to); I=A['I']; m=I>=0; t=fl.T[I[m]]; B_=A['B'][m]; w=np.stack([1-B_[:,0]-B_[:,1],B_[:,0],B_[:,1]],1); P=(Bs['V'][t]*w[...,None]).sum(1); 
    if shot=='exit':
        if not hasattr(sh,'_bi'): sh._bi=[i for i,o in enumerate(fl.ob) if o.name in('belt','bgrit','blint')]
        b=np.isin(fl.to[I[m]],sh._bi); P[b,1]-=(at(to)-at(f))*mod.S
    return m,P
def mid(a,b,R=4):
    """what is seen half-way, how it moves, and which of the two pictures shows it"""
    h=(a+b)/2; f,z,_=fl.go(h,a); g,_,_=fl.go(h,b)
    if shot=='exit': f=sh.belt_flow(fl,h,a,f,at); g=sh.belt_flow(fl,h,b,g,at)
    sa=np.ones(z.shape,'f4'); sb=np.ones(z.shape,'f4')
    for to,s in((a,sa),(b,sb)): m,P=world(h,to); s[m]=seen(m,P,to)
    return f,g,z,sa,sb
def pack3(a,b,spread=True):
    M=pair(a,b,spread); mA,mB,z,sa,sb=mid(a,b); v=mB-mA
    if spread: v,z2=fl.spread(v,z,(a+b)/2,RR,False)
    else: z2=z
    v[np.abs(v).max(-1)>420]=0; k=float(max(M['fm'],np.percentile(np.abs(v),99.95)*1.02)); lo=M['lo']; n=np.clip(np.log(np.clip(np.minimum(z2,1e6),lo,lo*8)/lo)/np.log(8),0,1); vis=np.where(sa+sb<.5,.5,np.where(sa<.5,1.,np.where(sb<.5,0.,.5))).astype('f4'); M.update(v=Map(v,k),zM=One((1-n).astype('f4')),vis=One(vis)); return M
def new(M,CA,CB,F,rad=10.,out=None):
    q=Q; G=1-F; f,g,v=M['f'],M['g'],M['v']; cM=F-.5
    K=0 if F<.25 else 2 if F>.75 else 1; V=(f,v,g); Z=(M['zA'],M['zM'],M['zB']); c=(F,cM,G)
    def tr(k,s):
        x=q-c[k]*V[k](s)
        for _ in range(3): x=q-c[k]*V[k](x)
        return x,ln((x+c[k]*V[k](x)-q)*R)
    x,r=tr(K,q); z=np.where(r<1.6,Z[K](x),-1.)
    for i in range(8):
        t=i*.7853982; s=q+np.array([np.cos(t),np.sin(t)],'f4')*rad/R; y,ry=tr(K,s); zy=Z[K](y); w=(ry<1.6)&(zy>z+.004); z=np.where(w,zy,z); x=np.where(w[...,None],y,x); r=np.where(w,ry,r)
    def ab(k,x):
        if k==1: w=v(x); a,b=x-.5*w,x+.5*w; s=M['vis'](x); return a,b,1-ss(.7,.9,s),ss(.1,.3,s)
        if k==0: a=x; b=x+f(x); d=ln((b+g(b)-a)*R); return a,b,1.,1-ss(2.5,7,d)
        b=x; a=x+g(x); d=ln((a+f(a)-b)*R); return a,b,1-ss(2.5,7,d),1.
    def paint(k,x):
        a,b,sa,sb=ab(k,x); wa=G*sa+1e-4; wb=F*sb+1e-4; oa=np.maximum(-a,a-1).max(-1); ob=np.maximum(-b,b-1).max(-1); wa=wa*(1-ss(-.001,.004,oa)+1e-6); wb=wb*(1-ss(-.001,.004,ob)+1e-6); s=wa+wb; return (wa/s)[...,None]*pic(CA,a)+(wb/s)[...,None]*pic(CB,b)
    J=(1 if K!=1 else (0 if F<.5 else 2)); y,ry=tr(J,q); sure=(np.exp(-r*r*.35))[...,None]; sj=np.exp(-ry*ry*.35)[...,None]; second=sj*paint(J,y)+(1-sj)*(G*pic(CA,q)+F*pic(CB,q)); return sure*paint(K,x)+(1-sure)*second
if __name__=='__main__':
    for a in(8,20):
        C={f:colour(f) for f in(a,a+1,a+2)}; P2=pack3(a,a+2); P1=pack3(a,a+1)
        for F in(.12,.25,.3,.5,.75):
            T=colour(a+2*F); score(now(P2,C[a],C[a+2],F),T,f'{a} old step 2 F{F}'); score(new(P2,C[a],C[a+2],F,20.),T,f'{a} NEW step 2 F{F}',f'/home/claude/work/prev/sin_{a}_2_{int(F*100)}.png')
        for F in(.12,.25,.3,.5,.75):
            T=colour(a+F); score(now(P1,C[a],C[a+1],F),T,f'{a} old step 1 F{F}'); score(new(P1,C[a],C[a+1],F),T,f'{a} NEW step 1 F{F}',f'/home/claude/work/prev/sin_{a}_1_{int(F*100)}.png'); cv2.imwrite(f'/home/claude/work/prev/sin_{a}_u_{int(F*100)}.png',(T[...,::-1]*255).astype(np.uint8))

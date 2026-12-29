# the desk as a real table: dyed veneer in staves, sheets that lie flat and lift at the corners, and the things of a doctor's desk with their prints
class Top(Desk):
    """a flat table: what is seen of the paper is how it lifts"""
    def __init__(s,x0,x1,y0,y1,h=.2):
        s.h=h; ax=np.arange(x0/PX-6,x1/PX+6,h); ay=np.arange(-y1/PX-6,-y0/PX+6,h); s.X,s.Y=np.meshgrid(ax,ay); s.ax,s.ay=ax,ay; s.S=[]; s.Z=np.zeros(s.X.shape); s.Top=np.zeros(s.X.shape); s.box=(x0/PX-60,x1/PX+60,-y1/PX-60,-y0/PX+60)
    def paper(s,x,y,w,h,rot,mat,curl=.6,seed=1,name='sheet',step=.2,wave=.05,base=.012,corners=None,creases=(),lifts=(),under=0):
        """a sheet; x,y,w,h in design px. corners: how far each corner stands up in cm (tl,tr,br,bl) and creases, lifts: (u,v,height,radius) in cm from the middle. under: how many more sheets lie below, a little off"""
        rng=np.random.default_rng(seed); W,H=w/PX,h/PX; cx,cy=(x+w/2)/PX,-(y+h/2)/PX
        for q in range(under): a=under-q; s.paper(x+rng.normal()*5*a,y+rng.normal()*4*a+2*a,w,h,rot+rng.normal()*.35*a,mat,curl*.3,seed+31+q,name+'u%d'%q,.5,.02,base+q*.014,None if corners is None else tuple(c*.55 for c in corners),creases,lifts)
        base+=under*.014
        r=math.radians(-rot); c,sn=math.cos(r),math.sin(r); nx,ny=max(8,int(W/step)),max(8,int(H/step)); U,V=np.meshgrid(np.linspace(-W/2,W/2,nx+1),np.linspace(-H/2,H/2,ny+1)); X=cx+U*c-V*sn; Y=cy+U*sn+V*c
        f=lambda k,q,o=3:_fbm(U.ravel()*k+q*3.7+seed,V.ravel()*k-q*2.1,seed+q,o).reshape(U.shape); z=np.full(U.shape,base)
        cs=corners or tuple(curl*rng.uniform(.1,1.) for _ in range(4))
        for (sx,sy),k in zip(((-1,1),(1,1),(1,-1),(-1,-1)),cs):
            R=rng.uniform(5.5,9.5); an=rng.uniform(.55,1.0); d=(W/2-sx*U)*math.cos(an)+(H/2-sy*V)*math.sin(an); z=z+k*np.maximum(0,1-d/R)**2.0
        e=np.minimum(W/2-np.abs(U),H/2-np.abs(V)); z=z+wave*np.exp(-e/1.5)*f(.22,3,2)*1.6+wave*.35*f(.12,7)
        for ax_,at_,A,R in creases: d=np.abs((U if ax_=='x' else V)-at_); z=z+A*np.maximum(0,1-d/R)**1.4
        for u0,v0,A,R in lifts: z=z+A*np.exp(-((U-u0)**2+(V-v0)**2)/(R*R))
        P=np.stack([X,Y,z],-1).reshape(-1,3); I=np.arange((nx+1)*(ny+1)).reshape(ny+1,nx+1); F=np.stack([I[:-1,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1]],-1).reshape(-1,4); o=rawmesh(name,P,F,np.stack([U+seed*7.3,V],-1).reshape(-1,2),None,(mat,))
        xs,ys=s.X-cx,s.Y-cy; u,v=xs*c+ys*sn,-xs*sn+ys*c; m=(np.abs(u)<W/2)&(np.abs(v)<H/2); i2=np.clip((u+W/2)/W*nx,0,nx-1).astype(int); j2=np.clip((v+H/2)/H*ny,0,ny-1).astype(int); s.Top=np.where(m,np.maximum(s.Top,z[j2,i2]+.01),s.Top)
        s.at=lambda u,v:(cx+u*c-v*sn,cy+u*sn+v*c,float(z[int(np.clip((v+H/2)/H*ny,0,ny)),int(np.clip((u+W/2)/W*nx,0,nx))])+.012); s.dim=(W,H,r); return o
    def z(s,x,y): i=int(np.clip((x-s.ax[0])/s.h,0,len(s.ax)-1)); j=int(np.clip((y-s.ay[0])/s.h,0,len(s.ay)-1)); return float(s.Top[j,i])
    def table(s,mat):
        a,b,c,d=s.box; return rawmesh('table',[(a,c,0),(b,c,0),(b,d,0),(a,d,0)],[(0,1,2,3)],[(a,c),(b,c),(b,d),(a,d)],None,(mat,),smooth=False)
def wood(name='wood',lo=srgb('#164572'),hi=srgb('#3576ad'),w=4000.,tile=(96.,52.),rough=.42,grain=.8,turn=False):
    """dyed veneer from a scan, glued up in staves: every stave another piece of it. fine pores on top, a satin lacquer"""
    s=N(name); q=s.sep(s.attr('uv0').outputs['Vector']); x,y=(q[1],q[0]) if turn else (q[0],q[1]); yb=s.math('ADD',s.math('DIVIDE',y,w),.5); b=s.math('FLOOR',yb); f=s.math('FRACT',yb)
    wn=s.n('TexWhiteNoise',noise_dimensions='1D'); s.l(b,wn.inputs['W']); rc=s.sep(wn.outputs['Color']); r1,r2,r3=rc[0],rc[1],rc[2]
    u=s.math('ADD',s.math('DIVIDE',x,tile[0]),s.math('MULTIPLY',r1,7.31)); v=s.math('ADD',s.math('DIVIDE',y,tile[1]),s.math('MULTIPLY',r2,3.77)); L=s.img(TEX+'/wood_l.png',s.vec(u,v,0.),True).outputs[0]
    fb=s.noise(s.vec(s.math('MULTIPLY',x,1.1),s.math('MULTIPLY',y,34.),s.math('MULTIPLY',r3,50.)),1.,4,.62); po=s.noise(s.vec(s.math('MULTIPLY',x,2.6),s.math('MULTIPLY',y,46.),s.math('MULTIPLY_ADD',r3,40.,9.)),1.,2,.5); pore=s.ramp(po,[(.62,0.),(.72,1.)])
    k=s.math('MULTIPLY_ADD',s.math('SUBTRACT',L,.5),grain,.5); k=s.math('MULTIPLY_ADD',s.math('SUBTRACT',fb,.5),.42*grain,k,clamp=True); c=s.mix(k,lo,hi); c=s.mix(1.,c,s.ramp(r3,[(0.,(.86,.88,.90)),(1.,(1.10,1.09,1.07))]),'MULTIPLY'); c=s.mix(s.math('MULTIPLY',pore,.42*grain),c,tuple(z*.45 for z in lo))
    d=s.math('MULTIPLY',s.math('MINIMUM',f,s.math('SUBTRACT',1.,f)),w); gv=s.ramp(d,[(0.,0.),(.030,1.)]); c=s.mix(1.,c,s.ramp(d,[(0.,.30),(.022,.72),(.05,1.)]),'MULTIPLY')
    nb=s.bump(s.math('MULTIPLY_ADD',pore,-.7,s.math('MULTIPLY',fb,.35)),.30,.006,s.bump(gv,.6,.03)); p=s.set(s.n('BsdfPrincipled'),Base_Color=c,Roughness=s.math('MULTIPLY_ADD',s.math('SUBTRACT',.5,L),.16,rough),Normal=nb); p.inputs['Specular IOR Level'].default_value=.42; return s.end(p.outputs[0])
def sheetmat(name='sheet',col=(.875,.868,.845),trans=.14):
    """good smooth office paper: even, a breath of cloud, light goes through where it stands up"""
    s=N(name); uv=s.attr('uv0').outputs['Vector']; f=s.noise(uv,22.,4,.6); cl=s.noise(uv,.42,3,.55); c=s.mix(1.,col,s.ramp(f,[(.25,(.990,.989,.987)),(.75,(1.006,1.006,1.006))]),'MULTIPLY'); c=s.mix(1.,c,s.ramp(cl,[(.3,(.988,.987,.984)),(.7,(1.005,1.005,1.004))]),'MULTIPLY'); nb=s.bump(f,.05,.003,s.bump(s.noise(uv,1.4,3,.5),.05,.03))
    d=s.set(s.n('BsdfDiffuse'),Color=c,Roughness=.4,Normal=nb); t=s.set(s.n('BsdfTranslucent'),Color=c,Normal=nb); m=s.n('MixShader'); m.inputs[0].default_value=trans; s.l(d.outputs[0],m.inputs[1]); s.l(t.outputs[0],m.inputs[2]); return s.end(m.outputs[0])
def printed(name,base,ink,tex,vec,rough=.3,metal=0.,spec=.5,rough2=None,coat=0.):
    """a glossy thing with a print on it. vec: function of the builder -> texture vector"""
    s=N(name); t=s.img(TEX+'/'+tex,vec(s),True,'CLIP').outputs[0]; p=s.set(s.n('BsdfPrincipled'),Base_Color=s.mix(t,base,ink),Roughness=s.math('MULTIPLY_ADD',t,(rough2 or rough)-rough,rough),Metallic=metal); p.inputs['Specular IOR Level'].default_value=spec; p.inputs['Coat Weight'].default_value=coat; p.inputs['Coat Roughness'].default_value=.06; return s.end(p.outputs[0])
def arc(R,r,z0,z1,a0,a1,mat,n=40,name='label'):
    """a thin label round a barrel: r along z"""
    A=np.linspace(a0,a1,n); V=[(R*math.cos(a),R*math.sin(a),z) for z in (z0,z1) for a in A]; F=[(i,i+1,n+i+1,n+i) for i in range(n-1)]; U=[(k,1-i/(n-1)) for k in (0,1) for i in range(n)]; return rawmesh(name,V,F,U,None,(mat,))
def marker(loc,rot):
    """highlighter: chisel tip, ribbed collar, white barrel with the name on it, cap on the back; axis z, tip at 0"""
    Y=plain('hy',srgb('#ffd60f'),.26); Wt=plain('hw',srgb('#f2f0ea'),.24); D=plain('hd',srgb('#141b28'),.35); T=plain('ht',srgb('#ffe14d'),.9,0,.1); C=plain('hc',srgb('#0fb0f0'),.22); O=[]
    for m in (Y,Wt,C): p=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'); p.inputs['Subsurface Weight'].default_value=.12; p.inputs['Subsurface Radius'].default_value=(.2,.2,.2); p.inputs['Subsurface Scale'].default_value=.3
    O.append(rawmesh('tip',[(x*w/2,y*d/2,z+s*(x+1)*.5) for z,w,d,s in ((0,.44,.10,.20),(.16,.47,.20,.14),(.55,.50,.36,0),(1.15,.50,.42,0)) for x,y in ((-1,-1),(1,-1),(1,1),(-1,1))],[(4*j+i,4*j+(i+1)%4,4*j+4+(i+1)%4,4*j+4+i) for j in range(3) for i in range(4)]+[(3,2,1,0)],None,None,(T,),smooth=False))
    O.append(lathe([(.62,.30),(.62,.33),(.66,.36),(1.0,.42),(1.35,.47),(1.40,.47),(1.44,.45),(1.44,.40)],D,96)); P=[(1.42,.44),(1.44,.52)]
    for k in range(7): z=1.52+k*.20; P+=[(z,.585),(z+.04,.600),(z+.10,.600),(z+.14,.585),(z+.17,.562)]
    O.append(lathe(P+[(2.94,.60),(2.98,.60),(3.02,.58)],Y,128)); B=lambda z:.68+.03*math.sin((z-3.1)/6.9*math.pi); O.append(lathe([(3.0,.56),(3.0,.63),(3.02,.655),(3.05,.672),(3.10,.68)]+[(z,B(z)) for z in np.linspace(3.4,9.7,22)]+[(10.0,.68),(10.05,.668),(10.08,.64),(10.08,.56)],Wt,128)); O.append(lathe([(10.02,.60),(10.04,.670),(10.08,.690),(10.24,.690),(10.28,.678),(10.30,.62)],C,128)); O.append(lathe([(10.28,.58),(10.28,.66),(10.31,.695),(10.36,.710),(10.46,.717),(12.4,.70),(12.70,.682),(12.86,.64),(12.96,.55),(13.01,.40),(13.02,.20),(13.02,.0)],Y,128))
    lb=printed('mkp',srgb('#f2f0ea'),srgb('#03132a'),'mk.png',lambda s:s.attr('uv0').outputs['Vector'],.30,0.,.30,.42); n_=24
    zz=np.linspace(3.9,8.98,n_); a=np.linspace(math.radians(-90-38),math.radians(-90+38),30); V=[((B(z)+.0025)*math.cos(q),(B(z)+.0025)*math.sin(q),z) for z in zz for q in a]; F=[(i*30+j,i*30+j+1,(i+1)*30+j+1,(i+1)*30+j) for i in range(n_-1) for j in range(29)]; U=[(i/(n_-1),1-j/29) for i in range(n_) for j in range(30)]; O.append(rawmesh('label',V,F,U,None,(lb,)))
    b=rawmesh('clip',[(x,y,z) for z in (10.55,12.55) for x,y in ((-.17,-.86),(.17,-.86),(.17,-.68),(-.17,-.68))],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(3,2,1,0),(4,5,6,7)],None,None,(Y,),smooth=False); m=b.modifiers.new('b','BEVEL'); m.width=.07; m.segments=5; [setattr(p,'use_smooth',True) for p in b.data.polygons]; O.append(b); return group(O,loc,rot,name='marker')
def stethoscope(P,head,ang=0.,z=.45,turn=0.):
    """hose along P (cm), chest piece at head: steel cup, dark rubber ring, a pale membrane with its print"""
    R=N('rubber'); pb=R.set(R.n('BsdfPrincipled'),Base_Color=(*srgb('#122038'),1),Roughness=.40); pb.inputs['Specular IOR Level'].default_value=.5; R.l(R.bump(R.noise(R.n('TexCoord').outputs['Object'],5.,4,.6),.05,.02),pb.inputs['Normal']); R=R.end(pb.outputs[0])
    S=N('chrome'); ps=S.set(S.n('BsdfPrincipled'),Base_Color=(.74,.75,.77,1),Roughness=.13,Metallic=1.); S=S.end(ps.outputs[0]); Rb=plain('rim',srgb('#0f1a2c'),.34); tube([(x,y,zz) for x,y,zz in P],.47,R,n=40,res=24)
    W=printed('dia',srgb('#dfe4e8'),srgb('#0f5a94'),'dia.png',lambda s:s.vec(s.math('MULTIPLY_ADD',s.sep(s.n('TexCoord').outputs['Object'])[0],1/3.74,.5),s.math('MULTIPLY_ADD',s.sep(s.n('TexCoord').outputs['Object'])[1],1/3.74,.5),0.),.20,0.,.5,.35)
    # the membrane is a little domed: what stands above it slides over it
    dome=[(.44+.045*(1-(r/1.87)**2),r) for r in np.linspace(1.87,0,26)]
    O=[lathe([(-.30,0),(-.30,1.62),(-.24,1.80),(-.10,1.98),(.06,2.07),(.12,2.09),(.16,2.09),(.18,2.07)],S,200),lathe([(.14,2.06),(.15,2.12),(.19,2.165),(.27,2.19),(.36,2.18),(.43,2.14),(.475,2.07),(.485,1.99),(.475,1.92),(.44,1.88),(.42,1.86)],Rb,200),lathe(dome,W,200),lathe([(-.95,0),(-.95,1.18),(-.90,1.26),(-.80,1.30),(-.62,1.28),(-.45,1.05),(-.30,.95)],S,160)]
    O[2].rotation_euler=(0,0,turn)
    st=lathe([(1.86,.30),(1.90,.42),(1.96,.45),(2.14,.45),(2.20,.41),(2.24,.36),(2.62,.36),(2.66,.42),(2.70,.45),(2.86,.45),(2.90,.42),(2.94,.37),(3.9,.36)],S,96); st.rotation_euler=(0,math.pi/2,0); st.location=(0,0,-.06); O.append(st); return group(O,(head[0],head[1],z),(math.radians(1.5),math.radians(-1.),ang),name='chest')
def cup(x,y,z,rim=4.1,rot=0.,empty=False):
    P=N('porc'); pp=P.set(P.n('BsdfPrincipled'),Base_Color=(*srgb('#f1eee8'),1),Roughness=.10); pp.inputs['Specular IOR Level'].default_value=.55; P.l(P.bump(P.noise(P.n('TexCoord').outputs['Object'],.9,3),.03,.05),pp.inputs['Normal']); P=P.end(pp.outputs[0]); H=8.6
    # coffee: thin and light where it climbs the wall, and the surface bends there, so the window slides over it
    C=N('coffee'); o_=C.sep(C.n('TexCoord').outputs['Object']); rr=C.math('SQRT',C.math('ADD',C.math('MULTIPLY',o_[0],o_[0]),C.math('MULTIPLY',o_[1],o_[1]))); k=C.math('DIVIDE',rr,rim-.34); nz=C.noise(C.n('TexCoord').outputs['Object'],.8,4,.6); cr=C.ramp(C.math('MULTIPLY_ADD',C.math('SUBTRACT',nz,.5),.10,k),[(0.,(.0125,.0040,.0014)),(.80,(.017,.0058,.0019)),(.93,(.050,.018,.0055)),(.985,(.135,.056,.018))]); p=C.set(C.n('BsdfPrincipled'),Base_Color=cr,Roughness=.02); p.inputs['Specular IOR Level'].default_value=.5
    nv=C.n('Normal'); g=C.n('NewGeometry').outputs['Normal']; ad=C.n('VectorMath',operation='ADD'); C.l(g,ad.inputs[0]); q=C.math('MULTIPLY',C.math('POWER',k,2.),.055); C.l(C.vec(C.math('MULTIPLY_ADD',o_[0],.030,.0),C.math('MULTIPLY_ADD',o_[1],.030,.0),0.),ad.inputs[1]); nn=C.n('VectorMath',operation='NORMALIZE'); C.l(ad.outputs[0],nn.inputs[0]); C.l(C.bump(C.noise(C.n('TexCoord').outputs['Object'],.45,2),.05,.12,nn.outputs[0]),p.inputs['Normal']); cm=C.end(p.outputs[0])
    if empty:
        T_=N('worn'); g=T_.sep(T_.n('TexCoord').outputs['Object']); w=T_.noise(T_.n('TexCoord').outputs['Object'],1.1,4,.6); lv=T_.math('MULTIPLY_ADD',w,.5,g[2]); st_=T_.ramp(T_.math('DIVIDE',lv,10.),[(.10,.95),(.17,.35),(.30,.22),(.62,.16),(.665,.62),(.69,.05),(.72,0.)]); rr=T_.math('SQRT',T_.math('ADD',T_.math('MULTIPLY',g[0],g[0]),T_.math('MULTIPLY',g[1],g[1]))); ins=T_.math('LESS_THAN',rr,T_.math('MULTIPLY_ADD',g[2],.128,2.86)); col=T_.mix(T_.math('MULTIPLY',st_,ins),srgb('#f1eee8'),(.16,.062,.020)); P=T_.end(T_.set(T_.n('BsdfPrincipled'),Base_Color=col,Roughness=.12).outputs[0])
    lip=[(H-.16,rim+.01),(H-.10,rim+.005),(H-.045,rim-.02),(H-.01,rim-.065),(H,rim-.12),(H-.01,rim-.175),(H-.045,rim-.22),(H-.10,rim-.25),(H-.4,rim-.29)]
    O=[lathe([(0,0),(0,2.7),(.12,2.9),(.5,3.0),(4,3.7)]+lip+[(4,3.42),(1.,2.75),(.7,2.4),(.7,0)],P,200)]; lv_=H-1.35; LV,R0=(lv_,rim-.42) if not empty else (1.12,2.70); O.append(lathe([(LV,r) for r in np.linspace(R0*.5,R0,16)]+([(LV+.02,rim-.385),(LV+.06,rim-.362),(LV+.11,rim-.352)] if not empty else [(1.17,2.74)]),cm,200)); g_=np.linspace(-R0*.62,R0*.62,41); X_,Y_=np.meshgrid(g_,g_); I_=np.arange(1681).reshape(41,41); Q_=np.stack([I_[:-1,:-1],I_[:-1,1:],I_[1:,1:],I_[1:,:-1]],-1).reshape(-1,4); r_=np.hypot(X_,Y_).ravel(); Q_=Q_[(r_[Q_]<R0*.62).all(1)]; O.append(rawmesh('mid',np.stack([X_.ravel(),Y_.ravel(),np.full(1681,LV-.0008)],1),Q_,None,None,(cm,)))
    if not empty:
        rng=np.random.default_rng(5); Bm=N('bub'); lw=Bm.n('LayerWeight'); lw.inputs[0].default_value=.55; fc=lw.outputs['Facing']; tb=Bm.n('BsdfTransparent'); tb.inputs[0].default_value=(.93,.86,.78,1); fo=Bm.set(Bm.n('BsdfDiffuse'),Color=(.42,.24,.11)); gb=Bm.set(Bm.n('BsdfAnisotropic'),Color=(1.,1.,1.),Roughness=.04); m1=Bm.n('MixShader'); Bm.l(Bm.ramp(fc,[(.45,.10),(.86,.80)]),m1.inputs[0]); Bm.l(tb.outputs[0],m1.inputs[1]); Bm.l(fo.outputs[0],m1.inputs[2]); m2=Bm.n('MixShader'); m2.inputs[0].default_value=.10; Bm.l(m1.outputs[0],m2.inputs[1]); Bm.l(gb.outputs[0],m2.inputs[2]); Bm=Bm.end(m2.outputs[0]); V=[];F=[];n=0; T0=.9
        for i in range(46):
            a=T0+rng.normal()*.42; b=rng.lognormal(-2.75,.42); r0=rim-.42-b*.7-abs(rng.normal())*.16; px,py=r0*math.cos(a),r0*math.sin(a)
            u=np.linspace(0,2*np.pi,20,endpoint=False); prof=[(1.12,0),(1.0,.18),(.82,.40),(.5,.60),(.0,.70)]
            for rr_,zz_ in prof: V.append(np.stack([px+b*rr_*np.cos(u),py+b*rr_*np.sin(u),np.full(20,lv_+.004+b*zz_*.8)],1))
            for j in range(4): I=n+j*20+np.arange(20); J=n+j*20+np.roll(np.arange(20),-1); F.append(np.stack([I,J,J+20,I+20],1))
            n+=100
        O.append(rawmesh('bubbles',np.vstack(V),np.vstack(F),None,None,(Bm,)))
    hd=tube([(rim-.35,0,H-1.7),(rim+1.5,0,H-1.8),(rim+2.2,0,H-3.4),(rim+1.4,0,H-5.2),(rim-.6,0,H-5.8)],.42,P,n=40,res=20); O.append(hd); return group(O,(x,y,z),(0,0,rot),name='cup')
def curve(P,n=90):
    """a smooth line through (a,b) points"""
    P=np.array(P,float); q=np.concatenate([[2*P[0]-P[1]],P,[2*P[-1]-P[-2]]]); O=[]
    for i in range(1,len(q)-2):
        a,b,c,d=q[i-1:i+3]; t=np.linspace(0,1,max(2,n//(len(P)-1)),endpoint=False)[:,None]; O.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return [tuple(v) for v in np.vstack(O+[P[-1:]])]
def sip(x,y,z,rot=0.,rim=4.1,lamp=(3.4,2.2)):
    """the same cup when the coffee is drunk: a last sip that shows the glaze through it at its edge, a brown line where the coffee stood, one run where someone drank"""
    H=8.6; lv=1.10; IN=curve([(H-.10,rim-.25),(H-.7,rim-.315),(6.,3.62),(4.,3.40),(2.6,3.13),(1.75,2.80),(1.22,2.32),(.92,1.62),(.80,.8),(.78,0.)],140); R1=float(np.interp(lv,[p[0] for p in IN][::-1],[p[1] for p in IN][::-1]))
    W=N('worn2'); co=W.n('TexCoord').outputs['Object']; g=W.sep(co); th=W.math('ARCTAN2',g[1],g[0]); rr=W.math('SQRT',W.math('ADD',W.math('MULTIPLY',g[0],g[0]),W.math('MULTIPLY',g[1],g[1]))); n1=W.noise(co,.9,3,.55); n2=W.noise(co,3.4,4,.6); up=W.math('MULTIPLY_ADD',W.math('SUBTRACT',n1,.5),.26,g[2])
    line=W.ramp(W.math('DIVIDE',up,10.),[(.0,0.),(.612,0.),(.630,.18),(.6435,.85),(.6470,.10),(.700,.05),(.722,.16),(.7285,.62),(.7315,0.),(1.,0.)]); film_=W.ramp(W.math('DIVIDE',up,10.),[(.0,.42),(.14,.34),(.22,.16),(.45,.09),(.64,.07),(.655,.0),(1.,0.)])
    d=W.math('ABSOLUTE',W.math('SUBTRACT',th,-2.35)); run_=W.ramp(W.math('MULTIPLY',W.math('MULTIPLY_ADD',W.math('SUBTRACT',n1,.5),.20,d),rr),[(.0,.62),(.12,.50),(.20,.62),(.27,.0),(1.,0.)]); run_=W.math('MULTIPLY',run_,W.ramp(W.math('DIVIDE',g[2],10.),[(0.,1.),(.60,.85),(.80,.45),(.845,.0)]))
    ins=W.math('LESS_THAN',rr,W.math('MULTIPLY_ADD',g[2],.135,2.82)); k=W.math('MULTIPLY',W.math('MAXIMUM',W.math('MAXIMUM',line,film_),run_),W.math('MULTIPLY',W.ramp(n2,[(.25,.55),(.7,1.)]),ins)); col=W.mix(k,srgb('#f1eee8'),(.235,.098,.034)); p=W.set(W.n('BsdfPrincipled'),Base_Color=col,Roughness=.10); p.inputs['Specular IOR Level'].default_value=.55; W.l(W.bump(W.noise(co,.9,3),.03,.05),p.inputs['Normal']); W=W.end(p.outputs[0])
    lip=[(H-.16,rim+.01),(H-.10,rim+.005),(H-.045,rim-.02),(H-.01,rim-.065),(H,rim-.12),(H-.01,rim-.175),(H-.045,rim-.222)]
    O=[lathe([(0,0),(0,2.7),(.12,2.9),(.5,3.0),(4,3.7)]+lip+IN[:-1]+[(IN[-1][0],1e-4)],W,240)]
    C=N('lastsip'); co=C.n('TexCoord').outputs['Object']; o_=C.sep(co); rr=C.math('SQRT',C.math('ADD',C.math('MULTIPLY',o_[0],o_[0]),C.math('MULTIPLY',o_[1],o_[1]))); k=C.math('MULTIPLY_ADD',C.math('SUBTRACT',C.noise(co,.8,4,.6),.5),.10,C.math('DIVIDE',rr,R1)); cr=C.ramp(k,[(0.,(.020,.0070,.0026)),(.45,(.027,.0096,.0035)),(.70,(.056,.022,.0080)),(.86,(.135,.061,.0230)),(.95,(.285,.150,.066)),(1.,(.52,.34,.185))]); p=C.set(C.n('BsdfPrincipled'),Base_Color=cr,Roughness=.02); p.inputs['Specular IOR Level'].default_value=.5
    ad=C.n('VectorMath',operation='ADD'); C.l(C.n('NewGeometry').outputs['Normal'],ad.inputs[0]); C.l(C.vec(C.math('MULTIPLY',o_[0],.034),C.math('MULTIPLY',o_[1],.034),0.),ad.inputs[1]); nn=C.n('VectorMath',operation='NORMALIZE'); C.l(ad.outputs[0],nn.inputs[0]); C.l(C.bump(C.noise(co,.5,2),.05,.12,nn.outputs[0]),p.inputs['Normal']); cm=C.end(p.outputs[0])
    prof=[(lv+.075*max(0.,(r-(R1-.30))/.30)**2.6,r) for r in np.concatenate([np.linspace(1e-4,R1-.32,14),np.linspace(R1-.30,R1+.022,22)])]; O.append(lathe(prof,cm,200,'sip'))
    hd=tube([(rim-.35,0,H-1.7),(rim+1.5,0,H-1.8),(rim+2.2,0,H-3.4),(rim+1.4,0,H-5.2),(rim-.6,0,H-5.8)],.42,W,n=40,res=20); O.append(hd)
    # the lamp in the last sip: only gloss sees it
    for nm,R,h_,rm in (('shade',4.2,60.,[(0.,(5.,3.6,2.1)),(.30,(3.1,2.05,1.05)),(.62,(1.15,.70,.33)),(.90,(.42,.25,.12)),(1.,(.05,.03,.015))]),('bulb',1.0,59.,[(0.,(26.,22.,16.)),(.55,(22.,18.,12.)),(1.,(5.,3.6,2.1))])):
        E=N('lit_'+nm); e_=E.sep(E.n('TexCoord').outputs['Object']); rr=E.math('DIVIDE',E.math('SQRT',E.math('ADD',E.math('MULTIPLY',e_[0],e_[0]),E.math('MULTIPLY',e_[1],e_[1]))),R); em=E.n('Emission'); E.l(E.ramp(rr,rm),em.inputs[0]); em.inputs[1].default_value=1.; E=E.end(em.outputs[0])
        a=np.linspace(0,2*np.pi,48,endpoint=False); o=rawmesh(nm,[(R*math.cos(t),R*math.sin(t),0) for t in a],[tuple(range(48))[::-1]],None,None,(E,),smooth=False); o.location=(x+lamp[0],y+lamp[1],h_); o.visible_camera=o.visible_diffuse=o.visible_transmission=o.visible_shadow=o.visible_volume_scatter=False; o.name='pane_'+nm
    return group(O,(x,y,z),(0,0,rot),name='cup')
def wire(P,r,mat,name='wire'):
    cu=bpy.data.curves.new(name,'CURVE'); cu.dimensions='3D'; cu.bevel_depth=r; cu.bevel_resolution=6; cu.use_fill_caps=True; sp=cu.splines.new('POLY'); sp.points.add(len(P)-1)
    for b,p in zip(sp.points,P): b.co=(*p,1.)
    sp.use_smooth=True; o=link(bpy.data.objects.new(name,cu)); cu.materials.append(mat); return o
def clip(x,y,z,rot,sc=1.,out=.35):
    """a paper clip pushed over the upper edge of a sheet; x,y: the edge, z: height of the paper there, rot: turn of the sheet. what is under the paper stays under it"""
    S=bpy.data.materials.get('clipsteel') or plain('clipsteel',(.70,.71,.73),.18,1.); a=lambda cx,cy,r,q0,q1,n=18:[(cx+r*math.cos(q),cy+r*math.sin(q)) for q in np.linspace(q0,q1,n)]; pi=math.pi
    P=[(-.24,-1.35)]+a(0,out-.24,.24,pi,0,22)+[(.24,-1.9)]+a(-.07,-1.9,.31,0,-pi,22)[1:]+a(0,out-.30,.38,pi,0,26)+[(.38,-1.05)]; n=len(P); i1,i2,i3,i4=1,22,45,70; h=.05
    Z=[-h if i<=i1 else (-h+2*h*(i-i1)/(i2-i1) if i<i2 else (h if i<=i3 else (h-2*h*(i-i3)/(i4-i3) if i<i4 else -h))) for i in range(n)]; return group([wire([(px*sc,py*sc,q) for (px,py),q in zip(P,Z)],.040*sc,S)],(x,y,z),(0,0,rot),name='clip')
def staple(x,y,z,rot):
    S=bpy.data.materials.get('clipsteel') or plain('clipsteel',(.70,.71,.73),.18,1.); return group([wire([(-.60,0,-.03),(-.595,0,.012),(-.56,0,.026),(.56,0,.026),(.595,0,.012),(.60,0,-.03)],.024,S)],(x,y,z),(0,0,rot),name='staple')
def world(name='interior',rot=0.,k=1.,cam_=False):
    """what gloss sees all round: a real room. it lights nothing"""
    sc=bpy.context.scene; w=sc.world; w.use_nodes=True; t=w.node_tree; bg=t.nodes['Background']; p=TEX+'/%s.exr'%name; im=bpy.data.images.load(p,check_existing=True); e=t.nodes.new('ShaderNodeTexEnvironment'); e.image=im; m=t.nodes.new('ShaderNodeMapping'); m.inputs['Rotation'].default_value=(.62,.25,rot); g=t.nodes.new('ShaderNodeTexCoord'); t.links.new(g.outputs['Generated'],m.inputs[0]); t.links.new(m.outputs[0],e.inputs[0]); t.links.new(e.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=k; w.cycles_visibility.diffuse=False; w.cycles_visibility.camera=False; w.cycles_visibility.transmission=True; w.cycles_visibility.scatter=False; return bg

def block(name='block'):
    """the cut edge of a hundred leaves"""
    s=N(name); q=s.sep(s.n('TexCoord').outputs['Object']); n=s.noise(s.vec(0.,0.,s.math('MULTIPLY',q[2],95.)),1.,2,.5); p=s.set(s.n('BsdfDiffuse'),Color=s.ramp(n,[(.35,(.50,.485,.45)),(.65,(.84,.825,.79))]),Roughness=.7); return s.end(p.outputs[0])
def journal(d,x,y,w,h,rot,t,cover,seed=1,name='j'):
    """a bound journal: block of leaves, the cover folds down over the back on the left and stands up a little on the right"""
    rng=np.random.default_rng(seed); W,H=w/PX,h/PX; cx,cy=(x+w/2)/PX,-(y+h/2)/PX; r=math.radians(-rot); nx,ny=120,40; g=np.concatenate([np.linspace(0,.5,40)**1.6*W/(.5**1.6)*.05,np.linspace(.05,1,nx-39)[1:]*W])-W/2; U,V=np.meshgrid(g,np.linspace(-H/2,H/2,ny+1)); u=U+W/2
    z=np.full(U.shape,t); z=z-t*.42*np.maximum(0,1-u/.42)**2.4-.018*np.exp(-((u-.78)/.10)**2); k=rng.uniform(.10,.26); z=z+k*np.maximum(0,(u-W*.45)/(W*.55))**2.6*(.75+.5*_fbm(V.ravel()*.2+seed,U.ravel()*0+.5,seed,2).reshape(U.shape))+.012*_fbm(U.ravel()*.3+seed,V.ravel()*.3,seed+4,3).reshape(U.shape)
    c,sn=math.cos(r),math.sin(r); P=np.stack([cx+U*c-V*sn,cy+U*sn+V*c,z],-1).reshape(-1,3); m=U.shape[1]; I=np.arange(m*(ny+1)).reshape(ny+1,m); F=np.stack([I[:-1,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1]],-1).reshape(-1,4); o=rawmesh(name,P,F,np.stack([U+seed*7.3,V],-1).reshape(-1,2),None,(cover,))
    B=bpy.data.materials.get('leafblock') or block('leafblock'); e=.012; b=rawmesh(name+'b',[(a*(W/2-e)+(.06 if a<0 else 0),q*(H/2-e),zz) for zz in (.02,t-.02) for a,q in ((-1,-1),(1,-1),(1,1),(-1,1))],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],None,None,(B,),smooth=False); group([b],(cx,cy,0),(0,0,r),name=name+'g')
    bk=rawmesh(name+'k',[(cx+(-W/2)*c-v*sn,cy+(-W/2)*sn+v*c,zz) for zz in (.0,t*.58) for v in (-H/2,H/2)],[(0,1,3,2)],None,None,(cover,),smooth=False)
    # back cover, a hair wider
    q=rawmesh(name+'q',[(cx+a*c-b_*sn,cy+a*sn+b_*c,.012) for a,b_ in ((-W/2,-H/2),(W/2+.02,-H/2),(W/2+.02,H/2),(-W/2,H/2))],[(0,1,2,3)],None,None,(cover,),smooth=False)
    xs,ys=d.X-cx,d.Y-cy; uu,vv=xs*c+ys*sn,-xs*sn+ys*c; d.Top=np.where((np.abs(uu)<W/2)&(np.abs(vv)<H/2),np.maximum(d.Top,t+.2),d.Top); return o

def window(x,y,w,h,z=150.,k=2.6,col=(.88,.94,1.),bars=(2,3),gap=.09):
    """a window high above, only gloss sees it"""
    nx,ny=bars; e=emit('win%d%d'%(int(x),int(y)),col,k); O=[]
    for i in range(nx):
        for j in range(ny):
            a=w/nx; b=h/ny; X0_,Y0_=x-w/2+a*(i+gap/2),y-h/2+b*(j+gap/2); o=rawmesh('pane',[(X0_,Y0_,z),(X0_+a*(1-gap),Y0_,z),(X0_+a*(1-gap),Y0_+b*(1-gap),z),(X0_,Y0_+b*(1-gap),z)],[(3,2,1,0)],None,None,(e,)); o.visible_camera=o.visible_diffuse=o.visible_transmission=o.visible_shadow=o.visible_volume_scatter=False; O.append(o)
    return O

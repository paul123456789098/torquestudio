# the desk from above: cloth, sheets of paper, things of a night shift. 1 cm = 40 design px, y down in the layout, up in space
import os,sys
_h=globals().get('FILM_BL') or (os.path.expanduser('~/claude-blend/assets/re_vera/film/bl') if sys.platform=='darwin' else '/home/claude/film/bl')
exec(compile(open(_h+'/film.py').read(),'film','exec'))
PX=40.
def _hash2(ix,iz,s):
    h=(ix*374761393+iz*668265263+s*1274126177)&0xffffffff; h=((h^(h>>13))*1274126177)&0xffffffff; return ((h^(h>>16))&0xffffff)/16777215.
def _vn(x,z,s):
    ix=np.floor(x).astype(np.int64); iz=np.floor(z).astype(np.int64); fx=x-ix; fz=z-iz; fx=fx*fx*(3-2*fx); fz=fz*fz*(3-2*fz); a=_hash2(ix,iz,s); b=_hash2(ix+1,iz,s); c=_hash2(ix,iz+1,s); d=_hash2(ix+1,iz+1,s); return (a+(b-a)*fx)*(1-fz)+(c+(d-c)*fx)*fz
def _fbm(x,z,s,o=4):
    r=0;a=1;t=0
    for i in range(o): r=r+a*_vn(x*2**i+i*17.3,z*2**i-i*9.1,s+i*101); t+=a; a*=.5
    return r/t
def blur2(Z,s,h):
    k=max(1,int(3*s/h)); g=np.exp(-.5*(np.arange(-k,k+1)*h/s)**2); g/=g.sum(); P=np.pad(Z,((k,k),(k,k)),'edge'); P=np.apply_along_axis(lambda m:np.convolve(m,g,'valid'),0,P); return np.apply_along_axis(lambda m:np.convolve(m,g,'valid'),1,P)
class Desk:
    def __init__(s,x0,x1,y0,y1,seed=21,folds=22,amp=.8,h=.2):
        """region in design px"""
        s.h=h; ax=np.arange(x0/PX-6,x1/PX+6,h); ay=np.arange(-y1/PX-6,-y0/PX+6,h); s.X,s.Y=np.meshgrid(ax,ay); s.ax,s.ay=ax,ay; s.S=[]; rng=np.random.default_rng(seed); X,Y=s.X,s.Y; sh=X.shape; f=lambda k,q,o=3:_fbm(X.ravel()*k+q*3.1,Y.ravel()*k-q*1.7,seed+q,o).reshape(sh)-.5; Z=np.zeros(sh); wx,wy=f(.045,1)*13,f(.045,2)*13
        for k in range(folds):
            a=rng.uniform(0,np.pi); L=rng.uniform(16,46); cx,cy=rng.uniform(ax[0],ax[-1]),rng.uniform(ay[0],ay[-1]); xx,yy=X-cx+wx,Y-cy+wy; u=(xx*np.cos(a)+yy*np.sin(a))/(L*.5); d=-xx*np.sin(a)+yy*np.cos(a)+rng.normal()*2.2*u*u; w=rng.uniform(.8,2.3)*(1-.35*np.clip(np.abs(u),0,1)); A=amp*rng.uniform(.25,1.)*np.exp(-(np.abs(u)/.8)**3); q=np.where(d>0,1.,.62); Z+=A*np.exp(-np.abs(d/(w*q))**2.2)
        Z+=amp*.2*f(.11,3,4)+.07*f(.5,4)
        for P,Q,st,o in ((X,Y,15.2,4.1),(Y,X,13.1,-2.9)):
            q=(P-o+.12*np.sin(Q*.21)+.05*np.sin(Q*.9))/st; d=np.abs(q-np.round(q))*st; g=np.where(np.round(q)%2==0,1.,-1.); Z+=g*(.085*np.exp(-(d/.10)**1.3)+.14*np.exp(-d/1.4))
        s.Z=Z-Z.min(); s.Top=np.full(sh,-9.)
    def sheet(s,x,y,w,h,rot,mat,curl=.6,seed=1,lift=.05,name='sheet',step=.22,flat=1.,creases=()):
        """a sheet of paper; x,y,w,h in design px (top left before turning), rot in degrees clockwise as in css"""
        rng=np.random.default_rng(seed); W,H=w/PX,h/PX; cx,cy=(x+w/2)/PX,-(y+h/2)/PX; r=math.radians(-rot); c,sn=math.cos(r),math.sin(r); nx,ny=max(8,int(W/step)),max(8,int(H/step)); U,V=np.meshgrid(np.linspace(-W/2,W/2,nx+1),np.linspace(-H/2,H/2,ny+1)); X=cx+U*c-V*sn; Y=cy+U*sn+V*c
        xs,ys=s.X-cx,s.Y-cy; u,v=xs*c+ys*sn,-xs*sn+ys*c; ins=np.minimum(W/2-np.abs(u),H/2-np.abs(v)); m=ins>-.4
        B=blur2(np.maximum(s.Z,s.Top),2.6,s.h)*flat+s.Z[m].mean()*(1-flat); lvl=B+.06
        s.Z=np.where(m,np.minimum(s.Z,B+.02),s.Z); fi=np.clip((X-s.ax[0])/s.h,0,len(s.ax)-1.001); fj=np.clip((Y-s.ay[0])/s.h,0,len(s.ay)-1.001); i=fi.astype(int); j=fj.astype(int); a=fi-i; b=fj-j; z=(lvl[j,i]*(1-a)+lvl[j,i+1]*a)*(1-b)+(lvl[j+1,i]*(1-a)+lvl[j+1,i+1]*a)*b
        z=z+lift*(_fbm(U.ravel()*.16+seed*3,V.ravel()*.16,seed+50,3).reshape(U.shape)-.35)*1.6
        for sx,sy in ((-1,-1),(1,-1),(1,1),(-1,1)):
            R=rng.uniform(4.5,10); k=curl*rng.uniform(.15,1.25); d=np.hypot(U-sx*W/2,(V-sy*H/2)*rng.uniform(.7,1.4)); z=z+k*np.maximum(0,1-d/R)**2.2
        # it was folded once: the panels lean, the crease keeps standing
        for ax_,at_,A,R in creases: d=np.abs((U if ax_=='x' else V)-at_); z=z+A*np.maximum(0,1-d/R)+.35*A*np.exp(-(d/.35)**1.2)
        e=np.minimum(W/2-np.abs(U),H/2-np.abs(V)); z=z+.05*curl*np.exp(-e/.6)*(_fbm(U.ravel()*.4,V.ravel()*.4+seed,seed+9,2).reshape(U.shape))
        # what lies underneath carries it: never through each other
        def at(G): return (G[j,i]*(1-a)+G[j,i+1]*a)*(1-b)+(G[j+1,i]*(1-a)+G[j+1,i+1]*a)*b
        def wide(G,k=2):
            for _ in range(k): Q=np.pad(G,1,'edge'); G=np.max([Q[1:-1,1:-1],Q[:-2,1:-1],Q[2:,1:-1],Q[1:-1,:-2],Q[1:-1,2:]],0)
            return G
        z=np.maximum(z,at(wide(s.Top))+.035); W2=np.clip((u+W/2)/W*nx,0,nx-1e-3); H2=np.clip((v+H/2)/H*ny,0,ny-1e-3); i2=W2.astype(int); j2=H2.astype(int); a2=W2-i2; b2=H2-j2; zs=(z[j2,i2]*(1-a2)+z[j2,i2+1]*a2)*(1-b2)+(z[j2+1,i2]*(1-a2)+z[j2+1,i2+1]*a2)*b2; s.Top=np.where(ins>=-.05,np.maximum(s.Top,zs),s.Top)
        P=np.stack([X,Y,z],-1).reshape(-1,3); I=np.arange((nx+1)*(ny+1)).reshape(ny+1,nx+1); F=np.stack([I[:-1,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1]],-1).reshape(-1,4); o=rawmesh(name,P,F,np.stack([U+seed*7.3,V],-1).reshape(-1,2),None,(mat,)); s.top=(cx,cy); return o
    def slab(s,x,y,w,h,rot,t,mat,name='slab'):
        """a thick thing under a cover: a journal without its cover"""
        W,H=w/PX,h/PX; cx,cy=(x+w/2)/PX,-(y+h/2)/PX; r=math.radians(-rot); c,sn=math.cos(r),math.sin(r); xs,ys=s.X-cx,s.Y-cy; u,v=xs*c+ys*sn,-xs*sn+ys*c; m=np.minimum(W/2-np.abs(u),H/2-np.abs(v))>0; z=float(np.percentile(np.maximum(s.Z,s.Top)[m],80))+.01; s.Z=np.where(m,np.minimum(s.Z,z-.01),s.Z)
        O=[rawmesh(name,[(a*W/2,b*H/2,q) for q in (z,z+t) for a,b in ((-1,-1),(1,-1),(1,1),(-1,1))],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],None,None,(mat,),smooth=False)]; group(O,(cx,cy,0),(0,0,r),name=name); s.Top=np.where(m,np.maximum(s.Top,z+t),s.Top)
    def z(s,x,y): i=int(np.clip((x-s.ax[0])/s.h,0,len(s.ax)-1)); j=int(np.clip((y-s.ay[0])/s.h,0,len(s.ay)-1)); return float(s.Z[j,i])
    def cloth(s,mat):
        ny,nx=s.Z.shape; I=np.arange(nx*ny).reshape(ny,nx); F=np.stack([I[:-1,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1]],-1).reshape(-1,4); V=np.stack([s.X,s.Y,s.Z],-1).reshape(-1,3); return rawmesh('drape',V,F,V[:,:2],None,(mat,))
def stock(name='stock',col=(.80,.775,.715),tooth=1.):
    """heavy uncoated paper: fibres, a little cloud when light passes, soft tooth"""
    s=N(name); uv=s.attr('uv0').outputs['Vector']; f1=s.noise(uv,30.,6,.75); f3=s.noise(uv,8.5,3,.55); f4=s.noise(s.scale(uv,(1.,1.35,1.)),17.,3,.6); f2=s.noise(s.scale(uv,(3.,22.,1.)),1.,5,.7,'3D',1.5); cl=s.noise(uv,.55,4,.6); c=s.mix(1.,col,s.ramp(f1,[(.25,(.925,.92,.905)),(.75,(1.045,1.045,1.045))]),'MULTIPLY'); c=s.mix(1.,c,s.ramp(cl,[(.3,(.965,.96,.95)),(.7,(1.015,1.012,1.01))]),'MULTIPLY'); c=s.mix(s.ramp(f2,[(.70,0.),(.80,.16)]),c,(.52,.46,.38))
    nb=s.bump(s.math('ADD',s.math('MULTIPLY',f1,1.),s.math('MULTIPLY',f2,.35)),.42*tooth,.010,s.bump(s.math('ADD',f3,s.math('MULTIPLY',f4,.6)),.85*tooth,.050)); d=s.set(s.n('BsdfDiffuse'),Color=c,Roughness=.7,Normal=nb); t=s.set(s.n('BsdfTranslucent'),Color=c,Normal=nb); m=s.n('MixShader'); m.inputs[0].default_value=.14; s.l(d.outputs[0],m.inputs[1]); s.l(t.outputs[0],m.inputs[2]); return s.end(m.outputs[0])
def fine(name='fine',col=(.86,.85,.825)):
    """a good smooth sheet: calendered, only a breath of cloud in it, no tooth. what makes it paper is how it lies and how light goes through"""
    s=N(name); uv=s.attr('uv0').outputs['Vector']; f=s.noise(uv,26.,4,.6); cl=s.noise(uv,.42,3,.55); c=s.mix(1.,col,s.ramp(f,[(.25,(.988,.987,.985)),(.75,(1.008,1.008,1.008))]),'MULTIPLY'); c=s.mix(1.,c,s.ramp(cl,[(.3,(.985,.984,.980)),(.7,(1.006,1.005,1.004))]),'MULTIPLY'); nb=s.bump(f,.05,.004,s.bump(s.noise(uv,1.6,3,.5),.05,.03))
    d=s.set(s.n('BsdfDiffuse'),Color=c,Roughness=.5,Normal=nb); t=s.set(s.n('BsdfTranslucent'),Color=c,Normal=nb); m=s.n('MixShader'); m.inputs[0].default_value=.12; s.l(d.outputs[0],m.inputs[1]); s.l(t.outputs[0],m.inputs[2]); return s.end(m.outputs[0])
def lathe(prof,mat,n=72,name='l',squash=1.):
    """prof: (z, radius)"""
    a=np.linspace(0,2*np.pi,n,endpoint=False); V=np.concatenate([np.stack([r*np.cos(a),r*np.sin(a)*squash,np.full(n,z)],1) for z,r in prof]); m=len(prof); I=np.arange(n*m).reshape(m,n); F=np.stack([I[:-1],np.roll(I,-1,1)[:-1],np.roll(I,-1,1)[1:],I[1:]],-1).reshape(-1,4); o=rawmesh(name,V,F,None,None,(mat,)); md=o.modifiers.new('e','EDGE_SPLIT'); md.split_angle=math.radians(38); return o
def group(obs,loc,rot,sc=1.,name='g'):
    e=link(bpy.data.objects.new(name,None))
    for o in obs: o.parent=e
    e.location=loc; e.rotation_euler=rot; e.scale=(sc,)*3; return e
def marker(loc,rot):
    """highlighter: chisel tip, ribbed collar, white barrel, cap on the back; axis z, tip at 0"""
    Y=plain('hy',srgb('#ffd91a'),.34); Wt=plain('hw',srgb('#eeece6'),.30,bumpn=(40,.05,.004)); D=plain('hd',srgb('#1a2230'),.4); T=plain('ht',srgb('#ffe14d'),.9,0,.1); C=plain('hc',srgb('#14b4f2'),.3); O=[]
    O.append(rawmesh('tip',[(x*w/2,y*d/2,z+s*(x+1)*.5) for z,w,d,s in ((0,.44,.10,.20),(.16,.47,.20,.14),(.55,.50,.36,0),(1.15,.50,.42,0)) for x,y in ((-1,-1),(1,-1),(1,1),(-1,1))],[(4*j+i,4*j+(i+1)%4,4*j+4+(i+1)%4,4*j+4+i) for j in range(3) for i in range(4)]+[(3,2,1,0)],None,None,(T,),smooth=False))
    O.append(lathe([(.62,.30),(.62,.33),(.66,.36),(1.0,.42),(1.35,.47),(1.40,.47),(1.44,.45),(1.44,.40)],D)); P=[(1.42,.44),(1.44,.52)]
    for k in range(7): z=1.52+k*.20; P+=[(z,.585),(z+.05,.60),(z+.10,.60),(z+.15,.585),(z+.175,.562)]
    O.append(lathe(P+[(2.94,.60),(2.98,.60),(3.02,.58)],Y)); O.append(lathe([(3.0,.56),(3.0,.63),(3.03,.665),(3.10,.68)]+[(z,.68+.03*math.sin((z-3.1)/6.9*math.pi)) for z in np.linspace(3.4,9.7,22)]+[(10.0,.68),(10.06,.665),(10.08,.63),(10.08,.56)],Wt)); O.append(lathe([(10.02,.60),(10.05,.675),(10.10,.69),(10.24,.69),(10.29,.675),(10.30,.62)],C)); O.append(lathe([(10.28,.58),(10.28,.66),(10.33,.70),(10.42,.715),(12.4,.70),(12.75,.68),(12.92,.62),(13.0,.50),(13.02,.30),(13.02,.0)],Y))
    b=rawmesh('clip',[(x,y,z) for z in (10.55,12.55) for x,y in ((-.17,.68),(.17,.68),(.17,.86),(-.17,.86))],[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(3,2,1,0),(4,5,6,7)],None,None,(Y,),smooth=False); m=b.modifiers.new('b','BEVEL'); m.width=.05; m.segments=3; O.append(b); return group(O,loc,rot,name='marker')
def tube(P,r,mat,name='tube',n=20,res=10):
    """a hose through points"""
    cu=bpy.data.curves.new(name,'CURVE'); cu.dimensions='3D'; cu.bevel_depth=r; cu.bevel_resolution=n//4; cu.resolution_u=res; sp=cu.splines.new('BEZIER'); sp.bezier_points.add(len(P)-1)
    for b,p in zip(sp.bezier_points,P): b.co=p; b.handle_left_type=b.handle_right_type='AUTO'
    o=link(bpy.data.objects.new(name,cu)); cu.materials.append(mat); return o
def stethoscope(P,head,ang=0.,z=.45):
    """hose along P (cm), chest piece at head"""
    R=plain('rubber',srgb('#16243c'),.42,0,.5,(9,.04,.01)); S=steel('chrome',.10); W=plain('dia',srgb('#d9dce0'),.28,0,.5,(3,.05,.02)); tube([(x,y,zz) for x,y,zz in P],.47,R); O=[lathe([(0,0),(0,1.95),(.06,2.12),(.18,2.2),(.34,2.2),(.42,2.12),(.44,2.0)],S,120),lathe([(.40,2.02),(.47,1.98),(.50,1.88),(.50,1.6),(.485,1.0),(.48,0)],W,120),lathe([(-.55,0),(-.55,.75),(-.5,.82),(-.02,.92),(0,1.2)],S,96)]
    st=lathe([(1.9,.36),(1.95,.40),(2.7,.40),(2.75,.44),(3.0,.44),(3.05,.40),(3.9,.38)],S,48); st.rotation_euler=(0,math.pi/2,0); st.location=(0,0,.05); O.append(st); return group(O,(head[0],head[1],z),(math.radians(3),math.radians(-2),ang),name='chest')
def pill(x,y,z,kind,rot,tilt=0.):
    c=srgb('#efc548') if kind==0 else srgb('#dc9a94'); m=bpy.data.materials.get('pill%d'%kind) or plain('pill%d'%kind,c,.38,0,.5,(14,.10,.012)); a,b,t=(.42,.42,.36) if kind==0 else (.68,.36,.40); P=[]
    for q in np.linspace(-1,1,29): k=abs(q); h=t/2*.55; P.append((q*t/2,1-max(0,(k-.45)/.55)**2.1))
    o=lathe([(z_,r) for z_,r in P],m,64); o.scale=(a,b,1); o.location=(x,y,z+t/2); o.rotation_euler=(tilt,0,rot); return o
def cup(x,y,z,rim=4.1,rot=0.,empty=False):
    P=plain('porc',srgb('#efece6'),.16,0,.5,(1.2,.03,.05)); C=N('coffee'); p=C.set(C.n('BsdfPrincipled'),Base_Color=(.030,.012,.004,1),Roughness=.03); p.inputs['Specular IOR Level'].default_value=.5; C.l(C.bump(C.noise(C.n('TexCoord').outputs['Object'],.35,2),.12,.2),p.inputs['Normal']); cm=C.end(p.outputs[0]); H=8.6
    if empty:
        q=P.node_tree; T_=N('worn'); g=T_.sep(T_.n('TexCoord').outputs['Object']); w=T_.noise(T_.n('TexCoord').outputs['Object'],1.1,4,.6); lv=T_.math('MULTIPLY_ADD',w,.5,g[2]); st_=T_.ramp(T_.math('DIVIDE',lv,10.),[(.10,.95),(.17,.35),(.30,.22),(.62,.16),(.665,.62),(.69,.05),(.72,0.)]); rr=T_.math('SQRT',T_.math('ADD',T_.math('MULTIPLY',g[0],g[0]),T_.math('MULTIPLY',g[1],g[1]))); ins=T_.math('LESS_THAN',rr,T_.math('MULTIPLY_ADD',g[2],.128,2.86)); col=T_.mix(T_.math('MULTIPLY',st_,ins),srgb('#efece6'),(.16,.062,.020)); P=T_.end(T_.set(T_.n('BsdfPrincipled'),Base_Color=col,Roughness=.18).outputs[0])
    O=[lathe([(0,0),(0,2.7),(.12,2.9),(.5,3.0),(4,3.7),(H-.12,rim),(H,rim-.10),(H-.06,rim-.24),(H-.4,rim-.30),(4,3.4),(1.,2.75),(.7,2.4),(.7,0)],P,128),lathe([(H-1.5,0),(H-1.5,rim-.38),(H-1.44,rim-.33)] if not empty else [(1.12,0),(1.12,2.70),(1.17,2.74)],cm,128)]; hd=tube([(rim-.35,0,H-1.7),(rim+1.5,0,H-1.8),(rim+2.2,0,H-3.4),(rim+1.4,0,H-5.2),(rim-.6,0,H-5.8)],.42,P); O.append(hd); return group(O,(x,y,z),(0,0,rot),name='cup')
def above(cx,cy,W=1512.,z=120.):
    """the lens straight over the point (design px), W design px wide"""
    c=cam((cx/PX,-cy/PX,z),(cx/PX,-cy/PX,0),50,None); c.rotation_mode='XYZ'; c.rotation_euler=(0,0,0); c.data.type='ORTHO'; c.data.ortho_scale=W/PX; c.data.clip_end=400; return c
def sun(at,el=34.,az=128.,power=1.,col=None,size=16.,dist=210.):
    """el above the table, az counter clockwise from the right"""
    e,a=math.radians(el),math.radians(az); p=Vector((at[0]+dist*math.cos(e)*math.cos(a),at[1]+dist*math.cos(e)*math.sin(a),dist*math.sin(e))); return area(p,(at[0],at[1],0),(size,size),640000*power,col or (1.,.93,.82),'sun',shape='DISK')

def room():
    """what steel and glaze see above the desk: a dark ceiling, a window with bars, a lamp far off. only mirrors see it"""
    def card(x,y,w,h,z,k,c):
        o=rawmesh('card',[(x-w/2,y-h/2,z),(x+w/2,y-h/2,z),(x+w/2,y+h/2,z),(x-w/2,y+h/2,z)],[(3,2,1,0)],None,None,(emit('e%d'%int(x*7+y*3+k*10),c,k),)); o.visible_camera=o.visible_diffuse=o.visible_transmission=o.visible_shadow=o.visible_volume_scatter=False; return o
    for i in range(3):
        for j in range(2): card(-95+i*34,70+j*42,30,38,150,3.2,(.86,.93,1.))
    card(120,-60,90,14,150,1.2,(1.,.86,.66)); card(0,0,900,900,170,.045,(.55,.72,1.))

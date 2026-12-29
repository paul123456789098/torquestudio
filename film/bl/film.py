# all shots of the film: what stands in front of the lens, where the camera is at every key, and what is written to disk
import os,sys
_h=globals().get('FILM_BL') or (os.path.expanduser('~/claude-blend/assets/re_vera/film/bl') if sys.platform=='darwin' else '/home/claude/film/bl')
exec(compile(open(_h+'/hero.py').read().replace("os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else os.path.expanduser('~/claude-blend/assets/re_vera/film/bl')","_h").split("if __name__=='__main__'")[0],'hero','exec'))
def cr(P,t):
    """smooth path through poses given at uneven times: P=[(time,vector)...]; monotone cubic in each number"""
    T=[p[0] for p in P]; V=np.array([np.atleast_1d(np.asarray(p[1],float)) for p in P]); n=len(T)
    if n==1: return V[0]
    d=(V[1:]-V[:-1])/np.diff(T)[:,None]; m=np.zeros_like(V); m[0],m[-1]=0,0
    for i in range(1,n-1):
        s=d[i-1]*d[i]; h0,h1=T[i]-T[i-1],T[i+1]-T[i]; w1,w2=2*h1+h0,h1+2*h0; m[i]=np.where(s>0,(w1+w2)/(w1/np.where(d[i-1]==0,1e-9,d[i-1])+w2/np.where(d[i]==0,1e-9,d[i])),0)
    t=min(max(t,T[0]),T[-1]); i=min(max(int(np.searchsorted(T,t,'right'))-1,0),n-2); h=T[i+1]-T[i]; s=(t-T[i])/h; return (2*s**3-3*s**2+1)*V[i]+(s**3-2*s**2+s)*h*m[i]+(-2*s**3+3*s**2)*V[i+1]+(s**3-s**2)*h*m[i+1]
def setcam(c,loc,at,mm,f,focus,shift=(0,0),roll=0.):
    aim(c,loc,at,roll); c.data.lens=mm; c.data.shift_x,c.data.shift_y=shift; c.data.dof.aperture_fstop=f/100.; c.data.dof.focus_distance=float((Vector(focus)-Vector(loc)).dot((Vector(at)-Vector(loc)).normalized())); bpy.context.view_layer.update()
def camrec(c):
    m=c.matrix_world; d=c.data; return dict(m=[round(float(m[i][j]),6) for i in range(3) for j in range(4)],mm=round(d.lens,4),sx=round(d.shift_x,5),sy=round(d.shift_y,5),fd=round(d.dof.focus_distance,3),fs=round(d.dof.aperture_fstop*100,3))
# ---------------------------------------------------------------- shot 1: round the heart, 2: into the leaves
HERO=dict(loc=(7,-130,24),at=(0,0,9.4),mm=85,f=2.8,fo=(-.5,-4.2,10),sh=(-.15,.02))
PUSH=[(0.,(7,-130,24),(0,0,9.4),85,2.8,(-.5,-4.2,10),(-.15,.02)),
      (.30,(5,-86,19),(0,-1,10.4),92,3.2,(-1.2,-4.2,11.2),(-.185,.0)),
      (.62,(3.4,-57,14.5),(-.1,-3,10.2),100,4.,(-1.9,-4.1,10.8),(-.262,.0)),
      (1.,(2.2,-45,10.5),(-.3,-3,8.0),100,4.,(-2.4,-4.0,8.2),(-.315,.0))]   # nearly straight in: the ring grows round the heart and never crosses the words on the left
def orbit(c,a):
    """a in degrees round the heart, the frame stays composed"""
    h=HERO; r=math.radians(a); x,y,z=h['loc']; q=lambda x,y:(x*math.cos(r)-y*math.sin(r),x*math.sin(r)+y*math.cos(r)); X,Y=q(x,y); fx,fy=q(h['fo'][0],h['fo'][1]); setcam(c,(X,Y,z+abs(a)*.04),h['at'],h['mm'],h['f'],(fx,fy,h['fo'][2]),h['sh'])
def push(c,u):
    g=lambda k:cr([(p[0],p[k]) for p in PUSH],u); setcam(c,g(1),g(2),float(g(3)[0]),float(g(4)[0]),g(5),tuple(g(6)))

# ---------------------------------------------------------------- shot 3: leaves slide out of the heart, some go back, four stay
class Sheets:
    Z=[6.95,7.45,7.98,8.50,9.02,9.50,10.05,10.55,11.02,11.55,12.05,12.62]; KEEP=[1,4,6,9]; DIR=math.radians(207); K=.0165
    def __init__(s,block,mp,seed=8):
        """takes the chosen leaves out of the block and makes them movable"""
        rng=np.random.default_rng(seed); f=np.load(GEO+'/block.npz'); S=f['S']; V,T,U,A=unpack(GEO+'/block.npz'); L=np.load(GEO+'/leaves.npy'); keep=np.ones(len(T),bool); s.L=[]; at={int(k):(int(a),int(n)) for k,a,n in S}
        for j,z in enumerate(s.Z):
            i=int(np.argmin(np.abs(L[:,3]-z))); k=int(L[i,0]); a,n=at[k]; keep[a:a+n]=False; t=T[a:a+n]; vs=np.unique(t); m=np.zeros(vs.max()+1,np.int32); m[vs]=np.arange(len(vs)); v=V[vs]; da=s.DIR+math.radians(rng.uniform(-3,3)+(j-5.5)*1.5); d=np.array([math.cos(da),math.sin(da)]); r=float(np.percentile(v[:,:2]@d,99.7))-.9
            o=rawmesh('leaf%d'%j,v,m[t],U[vs],A[vs],(mp,)); o.pass_index=j+1; s.L.append(dict(o=o,v=v,d=d,r=r,D=rng.uniform(4.6,6.2)+(.3 if j in s.KEEP else 0),yaw=math.radians(rng.uniform(-7,7)),z=float(v[:,2].mean()),k=k,c=v[:,:2].mean(0)))
        me=block.data; mats=list(me.materials); T2=T[keep]; k=A[T2[:,0],1]; mi=np.where(k==3,1,np.where((k==4)|(k==5),2,0)); bpy.data.objects.remove(block); s.block=rawmesh('block',V,T2,U,A,mats,mi)
        # index flags stuck between the leaves, they stick out of the closed heart too
        s.flag={}
        for j,q in enumerate(s.L):
            n=np.array([-q['d'][1],q['d'][0]]); X=q['v'][:,:2]; off=[-.7,1.2,.1,-1.6,.9,-.3,1.7,-1.1,.5,-.6,1.3,.2][j]*1.15; w,l=.60,2.6; c0=X.mean(0)@n; side=np.abs(X@n-c0-off)<.35; e=X[side][np.argmax(X[side]@q['d'])]; e=e+n*(c0+off-e@n); ot=[1.15,1.3,.95,1.2,1.35,1.,1.3,1.1,1.0,1.35,1.15,1.05][j]; tw=math.radians([3,-4,6,-2,5,-7,2,4,-5,-3,6,-4][j]); g=10; vv=[];ff=[]
            for x in range(g+1):
                t=(x/g)*l-(l-ot)
                for sd in (-.5,.5): vv.append((*(e+q['d']*t+n*(sd*w+math.tan(tw)*t)),q['z']+.016+.05*max(0,t)**2*(-1)**j*.6))
            for x in range(g): ff.append((2*x,2*x+1,2*x+3,2*x+2))
            vv=np.array(vv,np.float32); o=rawmesh('flag%d'%j,vv,ff,np.array([(x//2/g,x%2) for x in range(len(vv))]),None,(s.film(j),)); o.pass_index=j+1; q['fo']=o; q['fv']=vv
    def film(s,j):
        c=srgb('#39b6f2') if j in s.KEEP else srgb('#f1d96a'); m=N('flag%d'%j); d=m.n('BsdfDiffuse'); d.inputs[0].default_value=(*c,1); t=m.n('BsdfTranslucent'); t.inputs[0].default_value=(*c,1); g=m.n('BsdfAnisotropic'); g.inputs['Roughness'].default_value=.18; a=m.n('MixShader'); a.inputs[0].default_value=.45; m.l(d.outputs[0],a.inputs[1]); m.l(t.outputs[0],a.inputs[2]); b=m.n('MixShader'); b.inputs[0].default_value=.06; m.l(a.outputs[0],b.inputs[1]); m.l(g.outputs[0],b.inputs[2]); return m.end(b.outputs[0])
    def place(s,j,u):
        """slide in cm and turn at the time u"""
        q=s.L[j]; e=lambda a,b:ss_(a,b,u); a0=.02+.020*(11-j)+.012*((j*5)%7); out=e(a0,a0+.20)
        if j in s.KEEP: k=s.KEEP.index(j); t=q['D']*out+.9*e(.43+.02*k,.62+.02*k); al=e(.70,.94); tgt=6.7; t=t*(1-al)+tgt*al; yaw=q['yaw']*out*(1-al); return t,yaw,al
        back=e(.40+.012*((j*3)%8),.60+.012*((j*3)%8)); return q['D']*out*(1-back),q['yaw']*out*(1-back),0.
    def move(s,j,P,u):
        """rest position to world"""
        q=s.L[j]; t,yaw,al=s.place(j,u); c,sn=math.cos(yaw),math.sin(yaw); X=P[:,:2]-q['c']; X=np.stack([X[:,0]*c-X[:,1]*sn,X[:,0]*sn+X[:,1]*c],1)+q['c']; X=X+q['d']*t
        if al>0: X=X+(s.L[s.KEEP[0]]['c']-q['c'])*al*np.array([1.,1.])
        h=np.maximum(0,X@q['d']-q['r']); dz=-s.K*h*h/(1+.075*h)*(1+.10*math.sin(j*2.1))+.018*np.sin(X[:,0]*1.1+j)*np.minimum(h,1.); return np.concatenate([X,(P[:,2]+dz)[:,None]],1)
    def pose(s,u):
        for j,q in enumerate(s.L):
            for o,v in ((q['o'],q['v']),(q['fo'],q['fv'])): o.data.vertices.foreach_set('co',s.move(j,v,u).astype(np.float32).ravel()); o.data.update()
def ss_(a,b,x): t=min(max((x-a)/(b-a),0),1); return t*t*t*(t*(6*t-15)+10)
SHC=[(0.,(2.2,-45,10.5),(-.3,-3,8.0),100,4.,(-2.4,-4.0,8.2),(-.315,.0)),
     (.28,(-12,-86,30),(-3.6,-2.0,9.3),100,5.6,(-4.6,-4.2,9.8),(-.205,.0)),
     (.66,(-15,-80,29),(-4.4,-2.6,9.2),100,5.,(-7.2,-5.2,9.2),(-.20,.0)),
     (1.,(-19,-66,24),(-6.2,-4.0,8.9),100,4.5,(-9.6,-6.8,8.9),(-.185,.0))]
def sheetcam(c,u):
    g=lambda k:cr([(p[0],p[k]) for p in SHC],u); setcam(c,g(1),g(2),float(g(3)[0]),float(g(4)[0]),g(5),tuple(g(6)))
# ---------------------------------------------------------------- to disk: colour as a small exr, depth and object numbers at quarter size
def snap(path,ids=False):
    vl=bpy.context.view_layer; vl.use_pass_z=True; vl.use_pass_object_index=ids; tmp=os.path.dirname(path)+'/_tmp.exr'; shoot(tmp,multi=True)
    if MAC:
        try:
            import OpenImageIO as oi; ch={}; I=oi.ImageInput.open(tmp); i=0
            while I.seek_subimage(i,0):
                nm=list(I.spec().channelnames); px=I.read_image(format='float')
                for k,n in enumerate(nm): ch[n]=px[...,k]
                i+=1
            I.close()
            if not any(k.endswith('Combined.R') for k in ch): raise ValueError(str(list(ch)))
        except Exception as e: print('KEEP MULTILAYER',e,flush=True); os.rename(tmp,path+'_ml.exr'); return
    else:
        import OpenEXR; f=OpenEXR.File(tmp,separate_channels=True); ch={k:v.pixels.astype(np.float32) for q in f.parts for k,v in q.channels.items()}
    ke=lambda e:next(k for k in ch if k.endswith(e) and 'Combined_' not in k and 'Noisy' not in k); rgb=np.stack([ch[ke('Combined.'+c)] for c in 'RGB'],-1); z=ch[next(k for k in ch if k.endswith('Depth.V') or k.endswith('Depth.Z') or k.endswith('.Z') or k.endswith('Depth.X'))]
    H,W=z.shape; q=4 if W>1000 else 2; w,h=W//q,H//q; zz=z[:h*q,:w*q].reshape(h,q,w,q).transpose(0,2,1,3).reshape(h,w,-1); md=np.sort(zz,-1)[...,q*q//2]; ex=dict(z=md.astype(np.float32))
    if ids: o=ch[next(k for k in ch if 'Object Index' in k or 'IndexOB' in k)]; oo=o[:h*q,:w*q].reshape(h,q,w,q).transpose(0,2,1,3).reshape(h,w,-1); ex['id']=np.sort(oo,-1)[...,q*q//2].round().astype(np.uint8)
    np.savez_compressed(path+'.npz',**ex)
    if MAC: sp=oi.ImageSpec(W,H,3,oi.HALF); sp.attribute('compression','dwaa:35'); w_=oi.ImageOutput.create(path+'.exr'); w_.open(path+'.exr',sp); w_.write_image(rgb.astype(np.float32)); w_.close()
    else: OpenEXR.File({'compression':OpenEXR.DWAA_COMPRESSION,'type':OpenEXR.scanlineimage},{'RGB':rgb.astype(np.float16)}).write(path+'.exr')
PROBE=dict(lamps=(0,1,4,5),push=(36,),sheets=(18,36),orb=(),board=(0,),docs=(0,1),council=(20,),cabinet=(4,22),peers=(2,3),dome=(24,),desk2=(0,1),foot=(0,1),docs3=(0,1),desk3=(0,1),docs4=(0,1),desk4=(0,1),docs5=(0,1),desk5=(0,1),council3=(16,),cabinet3=(13,28),cabinet4=(42,),board3=(0,1),dome3=(24,))
def roll(name,keys,pose,cam_,ids=False,left=lambda:1e9,out=None,need=22):
    """renders the keys that are not there yet; every key leaves its camera next to it"""
    d=(out or globals().get('OUTF') or '/home/claude/film/frames')+'/'+name; os.makedirs(d,exist_ok=True); done=True; st=globals().get('STEP',1)
    # first one or two frames of every take to look at, then every fourth, every second, the rest
    if st==0: keys=[q for q in keys if q[0] in PROBE.get(name,())]
    elif st>1 and len(keys)>12: keys=[q for i,q in enumerate(keys) if q[0]%st==0 or i in(0,len(keys)-1)]
    for k,u in keys:
        p='%s/%03d'%(d,k)
        if os.path.exists(p+'.json'): continue
        if left()<need: done=False; break
        ex=pose(u) or {}; bpy.context.view_layer.update(); r=camrec(cam_); r.update(u=float(u),**ex); t=time.time(); snap(p,ids); r['t']=round(time.time()-t,1); open(p+'.json','w').write(json.dumps(r))
    return done
def theset(sheets=True):
    """the whole night set; the leaves that can move are taken out of the block"""
    o=build()[0]; ring(); night(); wall(); c=cam(HERO['loc'],HERO['at'],85,2.8,HERO['fo'],shift=HERO['sh']); s=Sheets(o,o.data.materials[0]); s.pose(0.); return s,c

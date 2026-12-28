# chicory growing out of the mouth of the can: seven basal leaves, two flowering stems. geometry for the browser, occlusion baked in Cycles
from common import *
rng=np.random.default_rng(4); H=155.73
V=[];N_=[];U=[];C=[];M=[];F=[];FX=[]; off=0
def nrmz(a): return a/(np.linalg.norm(a,axis=-1,keepdims=True)+1e-9)
def sm(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def curve(pts,n):
    """catmull-rom through the points, evenly spaced"""
    p=np.array(pts,float); p=np.vstack([2*p[0]-p[1],p,2*p[-1]-p[-2]]); out=[]
    for i in range(1,len(p)-2):
        for t in np.linspace(0,1,60,endpoint=False): a,b,c,d=p[i-1:i+3]; out.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    out.append(p[-2]); out=np.array(out); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(out,axis=0),axis=1))]; q=np.linspace(0,L[-1],n); return np.stack([np.interp(q,L,out[:,k]) for k in range(3)],1),L[-1]
def frames(P,up0):
    T=nrmz(np.gradient(P,axis=0)); S=np.zeros_like(P); u=np.array(up0,float)
    for i in range(len(P)): s=np.cross(T[i],u); s/=np.linalg.norm(s)+1e-9; S[i]=s; u=np.cross(s,T[i])
    return T,S,np.cross(S,T)
def push(v,n,uv,c,m,f,fx):
    global off; k=len(v); V.append(v);N_.append(n);U.append(uv);C.append(np.broadcast_to(np.asarray(c,float),(k,3)));M.append(np.full(k,m));F.append(np.asarray(f)+off);FX.append(np.broadcast_to(np.asarray(fx,float),(k,)));off+=k
def gridf(nu,nv,wrap=False): 
    i,j=np.meshgrid(np.arange(nu-1),np.arange(nv if wrap else nv-1),indexing='ij'); i=i.ravel();j=j.ravel();j2=(j+1)%nv; a=i*nv+j;b=i*nv+j2;c=(i+1)*nv+j2;d=(i+1)*nv+j; return np.concatenate([np.stack([a,b,c],1),np.stack([a,c,d],1)])
def gnorm(P,nu,nv,wrap=False):
    G=P.reshape(nu,nv,3); du=np.gradient(G,axis=0); dv=(np.roll(G,-1,1)-np.roll(G,1,1)) if wrap else np.gradient(G,axis=1); return nrmz(np.cross(dv,du)).reshape(-1,3)
def flex(y): return np.clip((y-(H-2))/75,0,1.4)**1.5
def tube(P,r,col,sides=10,m=0):
    T,S,B=frames(P,[.1,.2,.97]); th=np.arange(sides)/sides*2*np.pi; r=np.asarray(r)*np.ones(len(P)); rib=1+.07*np.cos(th*5)
    v=(P[:,None]+(np.cos(th)[None,:,None]*S[:,None]+np.sin(th)[None,:,None]*B[:,None])*(r[:,None]*rib[None])[...,None]).reshape(-1,3); n=nrmz(np.cos(th)[None,:,None]*S[:,None]+np.sin(th)[None,:,None]*B[:,None]).reshape(-1,3)
    uv=np.stack([np.tile(np.arange(sides)/sides,len(P)),np.repeat(np.linspace(0,1,len(P)),sides)],1); c=np.repeat(col,sides,0) if np.ndim(col)==2 else col; push(v,n,uv,c,m,gridf(len(P),sides,True)[:,::-1],np.repeat(flex(P[:,1]),sides))
def sq(p): return [np.array([q[0],q[1] if q[1]<H else H+(q[1]-H)*.76,q[2]],float) for q in p]
def under(y): # colour below the soil line: blanched, then blushing, then green
    t=sm(H-24,H-2,y)[:,None]; b=sm(H-14,H-6,y)[:,None]*sm(H+16,H+2,y)[:,None]; c=np.array([.80,.72,.52])*(1-t)+np.array([.118,.228,.036])*t; return c*(1-.45*b)+np.array([.40,.12,.10])*.45*b
def leaf(pts,Wm,seed,up0=(0,1,0),teeth=6,depth=.42,s0=.30,twist=0.,ripple=1.0):
    r=np.random.default_rng(seed); nu,nv=132,17; P,L=curve(sq(pts),nu); T,S,B=frames(P,up0); s=np.linspace(0,1,nu); t=np.linspace(-1,1,nv)
    if twist: a=twist*sm(.3,1,s); S,B=S*np.cos(a)[:,None]+B*np.sin(a)[:,None],B*np.cos(a)[:,None]-S*np.sin(a)[:,None]
    q=np.clip((s-s0)/(1-s0),0,1); base=np.sin(np.pi*np.clip(q**1.18*.93+.0,0,1))**.62*(q>0)+.0; pet=.085+.075*sm(0,s0,s); w0=np.maximum(base,pet*(1-q)**2)*(1-q**5*.0)*np.clip((1-q)/.13,0,1)**.55
    wL=np.ones(nu);wR=np.ones(nu); back=np.zeros((nu,2)); 
    for side,wa in((0,wL),(1,wR)):
        ph=r.uniform(0,.5); x=q*teeth+ph+.35*np.sin(q*7+seed+side); fr=x-np.floor(x); saw=np.where(fr<.72,fr/.72,(1-fr)/.28)**1.15; dd=depth*(1-.55*q)*(1+.35*np.sin(np.floor(x)*2.3+seed)); wa*=1-dd*saw; back[:,side]=(1-saw)*dd*.55
    Tt=t[None,:]; W=np.where(Tt<0,(w0*wL)[:,None],(w0*wR)[:,None])*Wm; X=Tt*W; bk=np.where(Tt<0,back[:,0:1],back[:,1:2])*np.abs(Tt)**1.6*W*.9
    z=.30*np.abs(X)*(1-.5*q)[:,None]+ripple*(np.abs(Tt)**2.2)*np.sin(q*teeth*3.6+seed+Tt*1.1)[:, :] if False else .26*np.abs(X)*(1-.4*q)[:,None]+ripple*(np.abs(Tt)**2.2)*np.sin((q*teeth*4.1)[:,None]+seed+Tt*1.1)*sm(.05,.3,q)[:,None]*(1.1+.8*np.sin(seed+q*5)[:,None])+.30*np.sin(q*22+seed)[:,None]*np.sin(Tt*2.6)
    v=P[:,None]+S[:,None]*X[...,None]+B[:,None]*z[...,None]-T[:,None]*bk[...,None]; v=v.reshape(-1,3); n=gnorm(v,nu,nv); 
    if (n*np.repeat(B,nv,0)).sum()<0: n=-n
    uv=np.stack([np.broadcast_to(.5+.5*X/Wm,(nu,nv)).ravel(),np.repeat(s,nv)],1); u=under(np.maximum.accumulate(P[:,1])); col=np.repeat(u,nv,0); push(v,n,uv,col,1,gridf(nu,nv),flex(v[:,1])); mk=min(1,Wm/9.); tube(P-B*(.35+.9*(1-s))[:,None]*mk,(1.55*(1-s)**.7+.16)*mk,u*(1-.25*sm(.2,1,s))[:,None]+np.array([.05,.0,.0])*sm(.1,.4,s)[:,None],8)
def flower(p,n,R,seed,openn=1.0):
    r=np.random.default_rng(seed); n=nrmz(np.array(n,float)); a=nrmz(np.cross(n,[.31,.2,.93])); b=np.cross(n,a); p=np.array(p,float); k=19
    for i in range(k):
        th=i/k*6.2832+r.normal()*.07; d=a*math.cos(th)+b*math.sin(th); sd=np.cross(n,d); nu,nv=26,9; s=np.linspace(0,1,nu); t=np.linspace(-1,1,nv); l=R*(1+.07*r.normal()); lift=(.30+.10*(i%2)+.05*r.normal())*openn; w=R*(.052+.080*np.sin(np.pi*np.clip(s*.80+.05,0,1))**.8+.03*s); w=w*(1+.05*r.normal())
        tip=np.where(True,.055*np.abs(((t*2.5+.5)%1)*2-1),0); rad=R*.055+l*s[:,None]*(1-tip[None]*sm(.9,1,s)[:,None]*1.0); hgt=R*(lift*s**.85-(.36+.10*r.normal())*s**2.6)[:,None]-.055*R*(1-np.abs(t)[None]**2)*sm(0,.5,s)[:,None]*(-1)+.018*R*np.cos(t*7.5)[None]*sm(.1,.5,s)[:,None]+.02*R*np.sin(s*9+i)[:,None]*t[None]
        tw=r.normal()*.10; v=(p+d*rad[...,None]+sd*(t[None]*w[:,None])[...,None]*math.cos(tw)+n*(hgt+t[None]*w[:,None]*math.sin(tw))[...,None]).reshape(-1,3); nn=gnorm(v,nu,nv); nn=nn*np.sign((nn@n).mean()+1e-9)
        g=np.repeat(s,nv)[:,None]; c=np.array([.36,.41,.86])*(1-sm(.0,.34,g))+np.array([.100,.165,.690])*sm(.0,.34,g); c=c*(1+.10*r.normal()); push(v,nn,np.stack([np.tile(t*.5+.5,nu),np.repeat(s,nv)],1),c,2,gridf(nu,nv),flex(v[:,1]))
    for i in range(15):   # anther tubes with split styles
        th=i*2.4; q=math.sqrt((i+.5)/15)*R*.15; d=a*math.cos(th)+b*math.sin(th); P,_=curve([p+d*q*.5,p+d*q*1.1+n*R*.17,p+d*q*1.8+n*R*(.33+.05*r.random())],9); tube(P,np.linspace(.024,.030,9)*R,np.array([[.050,.070,.36]]*6+[[.34,.38,.72]]*3),6,3)
    P,_=curve([p-n*R*.52,p-n*R*.28,p+n*R*.02],10); tube(P,R*np.array([.05,.085,.115,.125,.128,.125,.118,.115,.12,.13]),np.array([.115,.200,.050]),12)   # the green cup behind
    for i in range(9): th=i*.698+.2; d=a*math.cos(th)+b*math.sin(th); P,_=curve([p-n*R*.45+d*R*.09,p-n*R*.2+d*R*.145,p+n*R*.06+d*R*.19],8); tube(P,R*np.linspace(.040,.012,8),np.array([.135,.225,.060]),6)
def bud(p,n,R,seed):
    n=nrmz(np.array(n,float)); p=np.array(p,float); P,_=curve([p-n*R*.2,p+n*R*.6,p+n*R*1.5],14); tube(P,R*np.array([.18,.30,.38,.42,.43,.42,.40,.37,.33,.28,.23,.18,.12,.05]),np.concatenate([np.tile([.13,.22,.06],(9,1)),np.tile([.20,.27,.62],(5,1))]),12)
def stem(pts,r0,r1,n=70,q=True):
    P,L=curve(sq(pts) if q else pts,n); s=np.linspace(0,1,n); tube(P,r0*(1-s)+r1*s,under(np.maximum.accumulate(P[:,1]))*(1-.1*s)[:,None],12); return P
def bract(p,d,L,W,seed): leaf([p,np.array(p)+np.array(d)*L*.35+[0,L*.10,0],np.array(p)+np.array(d)*L*.75+[0,L*.08,0],np.array(p)+np.array(d)*L+[0,-L*.06,0]],W,seed,teeth=2,depth=.25,s0=.02,ripple=.3)
# the crown sits at x 8.7, 31 mm under the rim; the mouth is centred at x 10.6
cx,cy=8.7,H-32.5; mx=10.4; my=H-3.2
def way(dx,dz): return [(cx+dx*.75,cy,dz*.6-.4),(cx+dx*1.0+.6,cy+13,dz*.8-.2),(mx+dx*.92,my,dz)]
leaf(way(-6.0,-1.5)+[(-8,H+20,-3),(-23,H+35,2),(-39,H+35,10),(-52,H+20,17)],13.0,1,(.25,1,.15),8,.55,.27,.15)
leaf(way(5.6,-2.2)+[(25,H+21,-5),(44,H+35,-4),(66,H+33,3),(82,H+16,8)],13.0,2,(-.2,1,.1),8,.52,.27,-.2)
leaf(way(-3.2,3.6)+[(0,H+11,15),(-10,H+13,29),(-19,H-2,39),(-24,H-27,42)],12.0,3,(.1,1,-.1),7,.54,.26,.25)
leaf(way(3.4,4.2)+[(21,H+13,14),(32,H+17,25),(40,H+5,35),(45,H-16,40)],11.0,4,(-.1,1,-.1),6,.50,.26,-.3)
leaf(way(-1.4,-4.6)+[(3,H+29,-14),(-8,H+52,-20),(-23,H+68,-16),(-40,H+70,-9)],12.4,5,(.6,.7,.3),7,.52,.30,.4)
leaf(way(2.0,-4.4)+[(22,H+30,-14),(35,H+53,-17),(52,H+65,-12),(68,H+62,-6)],11.6,6,(-.6,.7,.3),7,.52,.30,-.3)
leaf(way(-5.0,1.4)+[(-9,H+12,6),(-27,H+20,15),(-43,H+14,24),(-52,H-3,29)],10.6,7,(.2,1,0),6,.50,.28,.3)
leaf(way(5.2,1.0)+[(24,H+12,5),(41,H+19,12),(56,H+12,20),(64,H-4,25)],10.0,8,(-.2,1,0),6,.50,.28,-.25)
leaf(way(.4,-5.6)+[(12,H+26,-16),(12,H+50,-28),(8,H+74,-30),(-2,H+90,-24)],11.0,9,(0,.4,.9),7,.52,.30,.1)
A=stem(way(-.6,.2)+[(5,H+24,3),(-4,H+48,6),(-17,H+66,8)],1.75,1.0); B=stem(way(1.8,-.6)+[(18,H+22,1),(26,H+42,4),(28,H+58,8)],1.6,.95)
E=stem([A[44],A[44]+[6,8,3],A[44]+[9,15,7]],.95,.6,26,False)
flower(A[-1]+[-.8,1.6,1.0],(-.42,.30,.86),20.5,1); flower(B[-1]+[.4,1.8,1.4],(.36,.22,.91),18.5,2); flower((A[44]+[9.4,16,7.6]),(.30,.62,.72),12.5,3,1.25)
bud(B[50]+[1.2,1.0,.4],(.8,.55,.2),3.2,1); bud(A[56]+[-1.0,.8,.6],(-.8,.5,.3),3.0,2); bract(B[50],(.85,.2,.35),19,3.4,31); bract(A[44],(-.80,.1,.45),21,3.6,32); bract(A[57],(.7,.25,.5),13,2.6,33)
v=np.concatenate(V);n=np.concatenate(N_);u=np.concatenate(U);c=np.concatenate(C);m=np.concatenate(M);f=np.concatenate(F);fx=np.concatenate(FX); log('verts',len(v),'tris',len(f),'range',v.min(0).round(1),v.max(0).round(1))
fn=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]); bad=(fn*n[f].sum(1)).sum(1)<0; f[bad]=f[bad][:,[0,2,1]]; log('flipped',int(bad.sum()))
# occlusion on both faces of every blade
def bake(ff):
    sc=reset(); o=mesh_obj('plant',v,ff); prof=__import__('json').load(open(os.environ.get('PROF','/home/claude/work/geo/can_profile.json'))); pr=np.array(prof['outer']); th=np.linspace(0,2*np.pi,97)[:-1]; pv=np.stack([pr[:,0][:,None]*np.sin(th),np.repeat(pr[:,1][:,None],96,1),pr[:,0][:,None]*np.cos(th)],-1).reshape(-1,3); mesh_obj('can',pv,grid(96,len(pr),True) if False else np.stack([np.arange((len(pr)-1)*96),np.arange((len(pr)-1)*96)//96*96+(np.arange((len(pr)-1)*96)+1)%96,np.arange((len(pr)-1)*96)//96*96+96+(np.arange((len(pr)-1)*96)+1)%96,np.arange((len(pr)-1)*96)+96],1)); bpy.ops.object.select_all(action='DESELECT'); bpy.context.view_layer.objects.active=o; o.select_set(True)
    ca=o.data.color_attributes.new('ao','FLOAT_COLOR','POINT'); o.data.color_attributes.active_color=ca; o.data.materials.append(principled('p')); sc.world.light_settings.distance=45; sc.cycles.samples=96
    bpy.ops.object.bake(type='AO',target='VERTEX_COLORS'); ao=np.empty(len(o.data.vertices)*4,np.float32); ca.data.foreach_get('color',ao); return ao.reshape(-1,4)[:,0]
if os.environ.get('AO','1')=='1': ao=bake(f); aob=bake(f[:,[0,2,1]]); log('ao',ao.mean(),aob.mean())
else: ao=aob=np.ones(len(v))
np.savez_compressed('/home/claude/work/geo/plant.npz',v=v,n=n,u=u,c=c,m=m,f=f,fx=fx,ao=ao,aob=aob)
if os.environ.get('SHOW'):
    sc=reset(); o=mesh_obj('plant',v,f); attr(o,'c',c,'FLOAT_VECTOR'); mt=principled('p',rough=.45); a_=mt.node_tree.nodes.new('ShaderNodeAttribute'); a_.attribute_name='c'; mt.node_tree.links.new(a_.outputs['Vector'],mt.node_tree.nodes['Principled BSDF'].inputs['Base Color']); mt.node_tree.nodes['Principled BSDF'].inputs['Transmission Weight'].default_value=0; o.data.materials.append(mt)
    prof=__import__('json').load(open('/home/claude/work/geo/can_profile.json')); pr=np.array(prof['outer']); th=np.linspace(0,2*np.pi,97)[:-1]; pv=np.stack([pr[:,0][:,None]*np.sin(th),np.repeat(pr[:,1][:,None],96,1),pr[:,0][:,None]*np.cos(th)],-1).reshape(-1,3); q=np.arange((len(pr)-1)*96); mesh_obj('can',pv,np.stack([q,q//96*96+(q+1)%96,q//96*96+96+(q+1)%96,q+96],1),mat=principled('al',(.8,.8,.8),.3,1))
    fl=mesh_obj('floor',[[-900,0,-900],[900,0,-900],[900,0,900],[-900,0,900],[-900,900,-300],[900,900,-300],[-900,0,-300],[900,0,-300]],[[3,2,1,0],[6,7,5,4]],mat=principled('pp',(.80,.74,.62),.9))
    el=math.radians(11); D=733/1.07; tgt=(0,104+8,0); co_=cam((0,tgt[1]+D*math.sin(el),D*math.cos(el)),tgt,20,int(os.environ.get('RX','1100')),int(int(os.environ.get('RX','1100'))*827/1512)); co_.rotation_euler=(-el,0,0); area((-420,520,420),(0,120,0),(300,420),9e6*1.2,(1,.96,.9)); bg=sc.world.node_tree.nodes['Background']; bg.inputs[0].default_value=(.9,.88,.84,1); bg.inputs[1].default_value=.55
    render('/home/claude/work/out/plant.png',int(os.environ.get('SPP','24')),denoise=False)

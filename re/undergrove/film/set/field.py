# SET 1. A clearing in river mist, the sun straight behind the can
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else os.path.expanduser('~/claude-blend/assets/re_undergrove/film'))
from parts import *
EL=math.radians(E('SEL',15.5)); AZ=math.radians(E('SAZ',-3.2)); SUN=np.array([math.sin(AZ)*math.cos(EL),math.sin(EL),-math.cos(AZ)*math.cos(EL)])
FOG=np.array([.250,.262,.235])*E('FOGK',.58); FOGD=E('FOGD',9500.); WARM=(1.,.64,.35)
def halo(m,d):
    q=m.math('MAXIMUM',m.n('VectorMath',{0:d,1:tuple(B(SUN))},operation='DOT_PRODUCT').outputs['Value'],0.); a=lambda p,k:m.math('MULTIPLY',m.math('POWER',q,p),k); return m.math('ADD',a(420.,E('H1',5.)),m.math('ADD',a(48.,E('H2',1.05)),a(8.,E('H3',.24))))
def tinted(m,base,g): return m.n('VectorMath',{0:base,1:m.mul(m.n('CombineXYZ',{0:WARM[0],1:WARM[1],2:WARM[2]}).outputs[0],g)},operation='ADD').outputs[0]
def world(gain=1.):
    w=bpy.context.scene.world; t=w.node_tree; t.nodes.clear(); m=Mat.__new__(Mat); m.m=w; m.t=t; m.out=t.nodes.new('ShaderNodeOutputWorld'); d=m.n('TexCoord').outputs['Generated']; s=m.n('SeparateXYZ',{0:d}); z=s.outputs[2]; y=s.outputs[1]
    c=m.mix(m.ramp(z,.0,.62),(*FOG,1),(.215,.255,.310,1)); c=tinted(m,c,halo(m,d))
    # the wood behind the camera: trunks and gaps, this is what the metal looks at
    n=m.noise(m.scaled(d,(7,7,1.3)),1.,3,.55).outputs[0]; n2=m.noise(m.scaled(d,(14,14,14)),1.,4,.6).outputs[0]; belt=m.math('MULTIPLY',m.ramp(z,.42,.10),m.ramp(y,.25,-.15)); c=m.mix(m.math('MULTIPLY',belt,m.ramp(m.math('ADD',n,m.math('MULTIPLY',n2,.25)),.50,.66,1.,.25)),c,(.018,.022,.017,1)); c=m.mix(m.ramp(z,.0,-.08),c,(.030,.023,.016,1))
    m.set(m.out.inputs[0],m.n('Background',{0:c,1:gain})); return m
def fogged(m,sh,start=1300.,d=None):
    v=m.n('CameraData').outputs['View Distance']; f=m.math('SUBTRACT',1.,m.math('EXPONENT',m.math('MULTIPLY',m.math('MAXIMUM',m.math('SUBTRACT',v,start),0.),-1./(d or FOGD)))); g=m.n('VectorMath',{0:m.n('NewGeometry').outputs['Incoming'],'Scale':-1.},operation='SCALE').outputs[0]; e=m.n('Emission',{0:tinted(m,FOG,halo(m,g)),1:1.}); return m.done(m.shmix(m.math('MULTIPLY',f,m.n('LightPath').outputs['Is Camera Ray']),sh,e))
def tree_lib(n=5,seed=80,leaves=2600):
    m=Mat('treeleaf'); c=m.attr('c').outputs['Vector']; b=m.bsdf(Base_Color=c,Roughness=.45); t=m.n('BsdfTranslucent',{0:m.n('VectorMath',{0:c,1:(2.6,2.7,.9)},operation='MULTIPLY').outputs[0]}); lm=fogged(m,m.shmix(.5,b,t)); m=Mat('bark'); bm=fogged(m,m.bsdf(Base_Color=(.045,.036,.026,1),Roughness=.9)); o=[]
    for i in range(n):
        r=np.random.default_rng(seed+i); b=Bag(); L=Bag(); top=1.; tr=curve([(0,0,0),(r.normal()*.03,.3,r.normal()*.03),(r.normal()*.05,.7,r.normal()*.05),(r.normal()*.06,1.,r.normal()*.06)],24); v,f=tube(tr,np.linspace(.030,.006,24),7); b.add(v,f); C=[]
        for j in range(26):
            t0=r.uniform(.22,.98); p=np.array([np.interp(t0,np.linspace(0,1,24),tr[:,a]) for a in range(3)]); a=r.uniform(0,6.28); l=r.uniform(.12,.34)*(1.15-.6*t0); e=p+np.array([math.cos(a)*l,l*r.uniform(.1,.9),math.sin(a)*l]); v,f=tube(curve([p,(p+e)/2+[0,-.02,0],e],8),np.linspace(.008,.002,8),4); b.add(v,f); C+=[(e,l*.45),((p+e)/2,l*.35)]
        N=leaves; w=np.array([c[1] for c in C]); k=r.choice(len(C),N,p=w/w.sum()); P=np.array([c[0] for c in C])[k]+r.normal(size=(N,3))*w[k][:,None]*.55; s=r.uniform(.014,.030,N); A=nz(r.normal(size=(N,3))+[0,-.5,0]); S=nz(np.cross(A,r.normal(size=(N,3)))); V=np.stack([P-A*s[:,None],P+S*s[:,None]*.42,P+A*s[:,None],P-S*s[:,None]*.42],1).reshape(-1,3); F=np.arange(N*4).reshape(N,4); col=np.array([.050,.062,.020])*(1+.35*r.normal(size=(N,1))).clip(.3,2)*(1+.1*r.normal(size=(N,3))); dry=r.random(N)<.16; col[dry]*=[2.4,1.35,.8]
        ob=b.obj(f'tr{i}b',bm); L.add(V,F,c=np.repeat(np.clip(col,.004,.5),4,0)); lo=L.obj(f'tr{i}l',lm,smooth=False); bpy.context.view_layer.objects.active=ob; [x.select_set(x in(ob,lo)) for x in D.objects]; bpy.ops.object.join(); o.append(ob)
    return coll('trees',o)
def far(r):
    m=Mat('field'); p=m.pos(); n=m.noise(p,.004,5,.6).outputs[0]; fm=fogged(m,m.bsdf(Base_Color=m.mix(n,(.030,.034,.012,1),(.060,.052,.020,1)),Roughness=.9)); a=np.linspace(0,2*np.pi,97)[:-1]; R=np.array([400,700,1500,4000,12000,60000]); co=np.stack([R[:,None]*np.cos(a),np.full((6,96),-14.),R[:,None]*np.sin(a)],-1).reshape(-1,3); mesh('farfield',B(co),np.array([[i*96+j,i*96+(j+1)%96,(i+1)*96+(j+1)%96,(i+1)*96+j] for i in range(5) for j in range(96)]),fm)
    # two rows of trees make a nave with the light at its end
    P=[];S=[]
    for z in(-1900,-3000,-4300,-6000,-8200,-11000,-15000,-20000,-27000):
        for sd in(-1,1):
            for x in(1.,1.75,2.6): P.append((sd*(560+(-z)*.215)*x*r.uniform(.92,1.12)+0,-20,z*r.uniform(.94,1.06))); S.append((1500+(-z)*.085)*r.uniform(.8,1.2))
    P=np.array(P); q=np.tile([.7071068,.7071068,0,0],(len(P),1)); a=r.uniform(0,np.pi,len(P)); sp=np.stack([np.cos(a),0*a,0*a,np.sin(a)],1); scatter('treesp',tree_lib(),B(P),np.array(S),sp,seed=4)
    m=Mat('ridge'); rm=fogged(m,m.bsdf(Base_Color=(.03,.034,.026,1),Roughness=.9),start=2500.,d=26000.); x=np.linspace(-90000,90000,300); y=3600+4200*fbm(np.stack([x*3e-5,0*x,0*x],1),1.,5,.5,2.1,8)+1600*(np.abs(x)/30000)**1.2; i=np.arange(299); mesh('ridge',B(np.concatenate([np.stack([x,0*x-100,0*x-60000],1),np.stack([x,y,0*x-60000],1)])),np.stack([i,i+1,i+301,i+300],1),rm,smooth=False)
SLOPE=E('SLOPE',.085)
def build(flav=1,open_=0.,q=1.,dew=1.,bg=True,door=False):
    r=np.random.default_rng(5); world()
    if bg: far(r)
    sun(SUN,E('SUNW',9.),1.6,(1.,.77,.50)); CARD=area((330,330,760),(0,95,0),(420,460),E('CARD',1.35e6),(1.,.97,.93)); CARD.name='card'; area((-520,180,520),(0,80,0),(120,420),E('STRIP',4.5e5),(.86,.94,1.))
    flat=lambda X,Z,H_:H_*sm(26,85,np.hypot(X,Z))*(.45+.55*sm(60,260,np.hypot(X,Z)))-1.2*sm(60,24,np.hypot(X,Z))+7*np.exp(-((X+150)**2+(Z+30)**2)/3600)+9*np.exp(-((X-170)**2+(Z+90)**2)/6400)-SLOPE*np.maximum(Z-34,0)-.020*np.maximum(np.abs(X)-150,0)
    g=Ground(420,1000,2,flat); so=m_soil('soilI',.62); st=m_stone(); away=lambda x,z,s:np.hypot(x,z)>29+s*.8; wet=m_soil('soilB',.66,False)
    big=dress(clods('clA',9,5,100),so); mid=dress(clods('clB',12,4,160),so); fine=dress(clods('clC',10,2,260),so); peb=dress(clods('pb',7,4,300,'stone'),st); fl=dress(clods('fl',6,3,700,'flake'),so)
    g.spread('peb',peb,int(150*q),1.6,7.5,2.1,330,STONE*.7,(-.45,.15),keep=away,raise_=True); g.spread('cl0',big,int(300*q),4.5,13,2.2,390,np.concatenate([HUM,CLAY]),(-.55,.05),keep=away,raise_=True); g.spread('cl1',mid,int(9000*q),1.2,4.5,2.3,360,np.concatenate([HUM,HUM,CLAY]),(-.35,.35),keep=away)
    g.spread('cl2',mid,int(60000*q),.45,1.3,2.3,230,np.concatenate([HUM,HUM,CLAY]),(-.1,.6),keep=away); g.spread('cl3',fine,int(150000*q),.18,.5,2.2,150,np.concatenate([HUM,HUM,CLAY,STONE[:2]*.7]),(0,.8),keep=away); g.spread('fl',fl,int(1600*q),.9,4.2,2.0,260,np.concatenate([CLAY,HUM,[(.16,.10,.05)]]),(.1,.8),keep=away); g.base(wet)
    # crumbs thrown up against the foot
    a=r.uniform(0,6.28,900); d=26.6+np.abs(r.normal(size=900))*2.2; s=r.uniform(.25,1.3,900)**1.3; scatter('foot',mid,B(np.stack([d*np.cos(a),g.at(d*np.cos(a),d*np.sin(a))+r.uniform(0,2.2,900)*np.exp(-(d-26.6)/2.5),d*np.sin(a)],1)),s,rquat(900,r),HUM[r.integers(0,5,900)],seed=77)
    cs=[(-74,20,46),(-128,-24,60),(-52,-62,44),(64,-34,42),(118,16,58),(156,-60,66),(-210,40,70),(218,30,60),(20,-120,60),(-62,80,28),(-170,-120,80),(96,92,34),(-120,110,38),(40,-46,30),(-36,-34,22),(-290,-40,60),(300,-70,60),(-60,-165,95),(72,-196,95),(0,-245,90),(176,-215,95),(-200,-215,95),(-300,-150,80),(310,-190,80),(-120,-330,115),(40,-345,115),(185,-330,115),(-285,-320,105),(315,-335,105)]
    R=r; n=int(98000*q); x=R.uniform(-380,380,n); z=R.uniform(-416,190,n); e=np.max([1-np.hypot(x-a,z-b)/c for a,b,c in cs],0)+.42*fbm(np.stack([x,0*x,z],1),.045,4,.6,2.1,33); kp=(e>.10)&(np.hypot(x,z)>28.6); x,z,e=x[kp],z[kp],e[kp]; h=(3.4+6.5*sm(.05,.75,e))*R.uniform(.7,1.25,len(x)); lift=5.5*sm(.1,.8,e)+2.2*fbm(np.stack([x,0*x,z],1),.09,3,.5,2.1,44); y=g.at(x,z)+lift-1.; nrm=nz(np.stack([R.normal(size=len(x))*.24,np.ones(len(x)),R.normal(size=len(x))*.24],1)); T=np.array([1,1,1])*(1+.24*R.normal(size=(len(x),1))); T*=np.stack([1+.55*sm(.45,.05,e),1+.12*sm(.45,.05,e),np.ones(len(x))],1); T*=(1+.35*fbm(np.stack([x,0*x,z],1),.03,3,.5,2.1,55))[:,None]
    tilt=qmul(quat_z(B(nrm),spin=np.zeros(len(x))),quat_z(np.tile([0,0,1.],(len(x),1)),r=R)); scatter('mossp',moss_lib(),B(np.stack([x,y,z],1)),h,tilt,np.clip(T,.25,2.4),seed=9); log('moss',len(x))
    w=R.random(len(x))<.40; scatter('mossdew',drops_lib('md',5,4,40,0.,1.1),B(np.stack([x[w]+nrm[w,0]*h[w],y[w]+h[w]*.98,z[w]+nrm[w,2]*h[w]],1)),R.uniform(.14,.62,w.sum())**1.25,seed=10)
    # fruiting stalks, each with its drop
    k=np.where((e>.32)&(R.random(len(x))<.030/max(q,.3)*.6))[0]; hs=R.uniform(9,19,len(k)); nn=nz(np.stack([R.normal(size=len(k))*.14,np.ones(len(k)),R.normal(size=len(k))*.14],1)); sq=qmul(quat_z(B(nn),spin=np.zeros(len(k))),quat_z(np.tile([0,0,1.],(len(k),1)),r=R)); sl=spore_lib(); vi=R.integers(0,6,len(k)); base=B(np.stack([x[k],y[k]+h[k]*.4,z[k]],1)); scatter('sporep',sl,base,hs,sq,np.clip(1+.25*R.normal(size=(len(k),1))+.05*R.normal(size=(len(k),3)),.4,2),vi=vi); log('stalks',len(k))
    tips=[]; 
    for i in range(6): a=np.random.default_rng(71+i).uniform(0,6.28); tips.append(B(np.array([math.cos(a)*.10+math.cos(a)*.14,.93,math.sin(a)*.10+math.sin(a)*.14])))
    tp=base+qrot(sq,np.array(tips)[vi]*hs[:,None]); kk=R.random(len(k))<.55; scatter('sporedew',drops_lib('sd',4,4,140,0.,1.5),tp[kk]-[0,0,.2],R.uniform(.45,.95,kk.sum()),np.tile([0,1.,0,0],(kk.sum(),1)),seed=15)
    # grass
    G=[]
    for n_,x0,x1,z0,z1,h0,h1 in((int(170*q),-330,330,-330,-60,50,170),(int(40*q),-320,-70,-60,120,35,120),(int(40*q),70,320,-60,120,35,120),(int(4200*q),-1500,1500,-2600,-420,80,260),(9,-150,-92,250,360,30,95),(8,88,150,240,350,28,90)): G.append(np.stack([R.uniform(x0,x1,n_),R.uniform(z0,z1,n_),R.uniform(h0,h1,n_)],1))
    G=np.concatenate(G); G=G[(np.hypot(G[:,0],G[:,1])>46)&~((np.abs(G[:,0])<104)&(G[:,1]>-34)&(G[:,1]<215))&~((np.abs(G[:,0])<70)&(G[:,1]<0)&(G[:,1]>-300)&(G[:,2]>90))]; yy=np.where((abs(G[:,0])<410)&(abs(G[:,1])<410),g.at(G[:,0],G[:,1]),-14)-2; gq=quat_z(B(nz(np.stack([R.normal(size=len(G))*.16,np.ones(len(G)),R.normal(size=len(G))*.16],1))),r=R); gl=grass_lib('grass',14,21,18,.0105,(.05,.85)); vi=R.integers(0,14,len(G)); gp=B(np.stack([G[:,0],yy,G[:,1]],1)); scatter('grassp',gl,gp,G[:,2],gq,tint(len(G),R,(.62,.60,.62)),vi=vi)
    # beads along the near blades
    dp=[];ds=[]
    for j in np.where(np.hypot(G[:,0],G[:,1])<430)[0]:
        P,W=LINES['grass'][vi[j]]; m_=R.integers(5,17); t=np.sort(R.uniform(.15,1.,m_)); t[-1]=1.; pp=np.stack([np.interp(t,np.linspace(0,1,len(P)),P[:,a]) for a in range(3)],1); ww=np.interp(t,np.linspace(0,1,len(P)),W)*R.choice([-1,1],m_)*.8; dp.append(gp[j]+qrot(np.repeat(gq[j:j+1],m_,0),B(pp)*G[j,2])+np.stack([ww*G[j,2]*.6,0*ww,0*ww],1)); s=R.uniform(.22,.75,m_)**1.1; s[-1]=R.uniform(.7,1.15); ds.append(s)
    dp=np.concatenate(dp); scatter('grassdew',drops_lib('gd',5,4,240,0.,1.6),dp-np.array([0,0,.1]),np.concatenate(ds),np.tile([0,1.,0,0],(len(dp),1)),seed=16)
    np.savez(OUT+'/glints_field.npz',p=np.concatenate([dp,tp[kk],np.stack([G[:,0],-G[:,1],yy+G[:,2]*.8],1)]))
    if door: c,fr=can_door(flav); dr=dew_on_can(c,dens=dew,front=lambda p:p[:,2]>-1.) if dew else []; [setattr(o,'parent',fr) for o in dr]; plant(c,dew=.8*dew if dew else 0); return dict(front=fr,can=c),g
    c=can(flav,open_)
    if dew: dew_on_can(c,dens=dew)
    plant(c,dew=.8*dew if dew else 0); return c,g
def shot(name='field_t'):
    W=E('W',640); lens=E('LENS',42.); camera((E('CX',0.),E('CY',46.),E('CZ',600.)),(E('TX',0.),E('TY',112.),0),lens,E('F',3.2),(0,E('FY',95.),26),W,int(round(W*9/16))); sc=bpy.context.scene
    if os.environ.get('CROP'): a=[float(v) for v in os.environ['CROP'].split(',')]; rr=sc.render; rr.use_border=rr.use_crop_to_border=True; rr.border_min_x,rr.border_max_x,rr.border_min_y,rr.border_max_y=a[0],a[2],1-a[3],1-a[1]
    out(OUT+'/'+E('NAME',name)+'.exr',E('SPP',32),E('THR',.0),passes=('z',)); log('done')
if __name__=='__main__' or os.environ.get('RUN'): reset(); build(q=E('Q',1.),dew=E('DEW',1.)); shot()

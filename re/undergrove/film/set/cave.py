# SET 2. Under the clearing: a hollow in the limestone, the root comes through its roof and reaches the water
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else os.path.expanduser('~/claude-blend/assets/re_undergrove/film'))
from parts import *
import inside as I0
E3=lambda n,d:tuple(float(x) for x in os.environ[n].split(',')) if n in os.environ else d
LAMPS=[(-118,58,96),(-72,66,112),(-24,72,120),(24,72,120),(72,66,112),(118,58,96)]
def m_lime(name='lime',inst=True):
    """wet limestone: warm grey, rusty seams, clay left in the pits, a skin of water"""
    m=Mat(name); p=m.pos(); c=m.attr('c',inst).outputs['Vector']; n=m.noise(p,.045,8,.62,.8).outputs[0]; n2=m.noise(p,.35,6,.65).outputs[0]; seam=m.n('TexWave',{'Vector':p,'Scale':.030,'Distortion':9.,'Detail':5.,'Detail Scale':1.3,'Detail Roughness':.65},bands_direction='Z').outputs['Fac'] if False else m.noise(m.scaled(p,(.02,.02,.11)),1.,6,.6,1.2).outputs[0]
    col=m.mix(m.ramp(n,.32,.70),(.115,.090,.064,1),(.40,.35,.275,1)); col=m.mix(m.math('MULTIPLY',m.ramp(seam,.52,.66),.65),col,(.26,.135,.055,1)); col=m.mix(m.math('MULTIPLY',m.ramp(n2,.56,.40),.55),col,(.050,.032,.020,1)); col=m.n('VectorMath',{0:col,1:c},operation='MULTIPLY').outputs[0]
    wet=m.ramp(m.noise(p,.028,4,.55).outputs[0],.36,.60); h=m.math('ADD',m.math('MULTIPLY',n,3.2),m.math('ADD',m.math('MULTIPLY',n2,.8),m.math('MULTIPLY',m.noise(p,2.2,5,.65).outputs[0],.22))); nn=m.bump(h,1.,.75); b=m.bsdf(Base_Color=m.mix(wet,col,m.mul(col,.62)),Roughness=m.mixf(wet,.72,.30),Specular_IOR_Level=.5,Normal=nn,Coat_Weight=m.math('MULTIPLY',wet,.85),Coat_Roughness=.06,Coat_IOR=1.33); m.set(b.inputs['Coat Normal'],m.bump(m.math('ADD',m.math('MULTIPLY',n,3.2),m.math('MULTIPLY',n2,.5)),1.,.55)); return m.done(b)
def m_pool(calm=.35):
    """still water: rings spreading from where a drop fell"""
    m=Mat('pool'); p=m.pos(); s=m.n('SeparateXYZ',{0:p}); n=m.noise(p,.045,3,.5).outputs[0]; h=m.math('MULTIPLY',n,calm)
    for x,z,l,a in((13.,2.,5.2,.55),(-52.,-34.,7.5,.32)):
        d=m.n('VectorMath',{0:p,1:(x,-z,0.)},operation='DISTANCE').outputs['Value']; h=m.math('ADD',h,m.math('MULTIPLY',m.math('SINE',m.math('MULTIPLY',d,2*math.pi/l)),m.math('MULTIPLY',a,m.math('EXPONENT',m.math('MULTIPLY',d,-1./26.)))))
    nn=m.bump(h,.55,.55); g=m.bsdf(Base_Color=(1,1,1,1),Roughness=0.,IOR=1.333,Transmission_Weight=1.,Normal=nn); lp=m.n('LightPath'); t=m.n('BsdfTransparent',{0:(.80,.93,.90,1)}); f=m.math('MAXIMUM',lp.outputs['Is Shadow Ray'],lp.outputs['Is Diffuse Ray']); return m.done(m.shmix(f,g,t))
def rock_lib(name,n,sub,seed):
    o=[]
    for i in range(n):
        v,f=ico(sub); r=np.random.default_rng(seed+i); pl=nz(r.normal(size=(11,3))); h=r.uniform(.60,.98,11); d=v@pl.T; rad=np.minimum(np.min(np.where(d>.05,h/np.maximum(d,.05),9),axis=1),1.15); rad=rad*(1+.13*fbm(v,1.4,4,.55,2.1,seed+i)+.07*fbm(v,4.5,5,.6,2.1,seed+i+31)-.07*np.clip(fbm(v,2.6,4,.55,2.1,seed+i+77,ridged=True),0,1)); o.append(mesh(f'{name}{i:02d}',v*rad[:,None]*r.uniform(.72,1.2,3),f))
    return coll(name,o)
def shell(r):
    """the hollow itself: an egg seen from inside, open towards the lens"""
    th=np.linspace(0,2*np.pi,421)[:-1]; ph=np.linspace(-.5*np.pi,.5*np.pi,240); T,P=np.meshgrid(th,ph,indexing='ij'); d=np.stack([np.cos(P)*np.sin(T),np.sin(P),np.cos(P)*np.cos(T)],-1).reshape(-1,3); k=1+.20*fbm(d,1.7,4,.55,2.1,5)+.09*fbm(d,5.,5,.6,2.1,6)-.06*np.clip(fbm(d,3.2,4,.55,2.1,7,ridged=True),0,1); c=d*k[:,None]*[176,98,140]+[0,6,-26]; return d,c,grid(420,240,True)
def build(q=1.,lamps=True,front=False):
    r=np.random.default_rng(12); lm=m_lime(); lb=m_lime('limeB',False); so=m_soil('caveSoil',.8); st=m_stone(); w=bpy.context.scene.world; w.node_tree.nodes['Background'].inputs[0].default_value=(.030,.028,.025,1); w.node_tree.nodes['Background'].inputs[1].default_value=E('AMB',1.)
    d,c,f=shell(r); keep=lambda i:(c[f[i]][...,2].max(-1)<74); ok=keep(np.arange(len(f))); hole=np.linalg.norm(c[f].mean(1)[:,[0,2]]-[14,-10],axis=1)<(26+7*fbm(c[f].mean(1),.08,3)); ok&=~(hole&(c[f].mean(1)[:,1]>30)); o=mesh('shell',B(c),f[ok][:,::-1],lb,attrs={'c':('FLOAT_VECTOR',np.tile([.8,.78,.75],(len(c),1)))})
    # blocks leaning out of the walls and the roof, a gravel shore, a bed under the water
    P=c[(c[:,2]<78)]; N=-nz((P-[0,6,-26])/np.array([176,98,140])**2); rk=dress(rock_lib('rock',9,6 if q>=1 else 5,900),lm); n=int(420*q); i=r.choice(len(P),n); p=P[i]; hh=np.hypot(p[:,0]-14,p[:,2]+10); k=~((hh<44)&(p[:,1]>30)); p,Nn=p[k],N[i][k]; s=np.minimum(5*(1-r.random(len(p))*.985)**(-1/1.7),30); scatter('rocks',rk,B(p-Nn*s[:,None]*.35),s,rquat(len(p),r),np.clip(np.array([1,.97,.92])*(1+.22*r.normal(size=(len(p),1)))*(1+.04*r.normal(size=(len(p),3))),.3,1.6),seed=3)
    mid=dress(clods('cvM',10,4,2100),so); pe=dress(clods('cvP',9,5,2300,'stone'),lm); n=int(9000*q); i=r.choice(len(P),n); s=np.minimum(.8*(1-r.random(n)*.98)**(-1/2.),4.2); k=np.hypot(P[i][:,0]-14,P[i][:,2]+10)>30; scatter('crust',mid,B(P[i][k]+N[i][k]*s[k][:,None]*.1),s[k],rquat(k.sum(),r),np.clip(np.concatenate([HUM,CLAY])[r.integers(0,8,k.sum())]*1.1,0,1),seed=4)
    bed=lambda x,z:-40+34*sm(.52,.98,np.sqrt((x/170)**2+((z+26)/135)**2))+5*fbm(np.stack([x,0*x,z],-1).reshape(-1,3),.02,4,.55,2.1,9).reshape(np.shape(x)); a=np.linspace(-185,185,220); X,Z=np.meshgrid(a,np.linspace(-175,80,150),indexing='ij'); Y=bed(X,Z)-4; mesh('bed',B(np.stack([X,Y,Z],-1).reshape(-1,3)),grid(220,150)[:,::-1],lb,attrs={'c':('FLOAT_VECTOR',np.tile([.7,.66,.6],(X.size,1)))})
    n=int(7000*q); x=r.uniform(-170,170,n); z=r.uniform(-160,74,n); s=np.minimum(1.5*(1-r.random(n)*.99)**(-1/1.75),11); y=bed(x,z)-4+s*r.uniform(.0,.7,n); scatter('gravel',pe,B(np.stack([x,y,z],1)),s,rquat(n,r),np.clip(np.array([(1.,.95,.86),(.8,.72,.62),(1.25,1.2,1.1),(.62,.50,.40),(1.1,.86,.62)])[r.integers(0,5,n)]*(1+.15*r.normal(size=(n,1))),.2,1.8),seed=5)
    if front:
        # the bed goes on towards a lens that is itself in the water
        rf=np.random.default_rng(77); a=np.linspace(-190,190,160); X,Z=np.meshgrid(a,np.linspace(66,190,70),indexing='ij'); Y=-25.5-.10*(Z-66)-5*np.exp(-(X/60)**2)+4*fbm(np.stack([X,0*X,Z],-1).reshape(-1,3),.03,4,.55,2.1,9).reshape(X.shape); mesh('bedF',B(np.stack([X,Y,Z],-1).reshape(-1,3)),grid(160,70)[:,::-1],lb,attrs={'c':('FLOAT_VECTOR',np.tile([.7,.66,.6],(X.size,1)))}); n=int(5200*q); x=rf.uniform(-150,150,n); z=rf.uniform(64,170,n); s=np.minimum(1.1*(1-rf.random(n)*.985)**(-1/1.8),6.2); y=-25.5-.10*(z-66)-5*np.exp(-(x/60)**2)+s*rf.uniform(0,.7,n); scatter('gravelF',pe,B(np.stack([x,y,z],1)),s,rquat(n,rf),np.clip(np.array([(1.,.95,.86),(.8,.72,.62),(1.25,1.2,1.1),(.62,.50,.40),(1.1,.86,.62)])[rf.integers(0,5,n)]*(1+.15*rf.normal(size=(n,1))),.2,1.8),seed=15); area((30,90,150),(6,-26,104),(60,40),E('FRONT',3.4e4),(.86,1.,.90),spread=70).name='front'
    a=np.linspace(-190,190,3); X,Z=np.meshgrid(a,np.linspace(-180,170,3),indexing='ij'); mesh('pool',B(np.stack([X,0*X,Z],-1).reshape(-1,3)),grid(3,3)[:,::-1],m_pool())
    # the root and everything that hangs from it
    sk=I0.m_skin(.35); rows=I0.interp_rows([(150,5.2,13,-9),(120,4.9,13,-8),(96,4.3,14.5,-6),(70,3.5,12.2,-3),(46,2.7,13.6,-1),(24,2.0,12.6,1),(6,1.5,13.4,2),(-10,1.05,12.4,2.4),(-22,.6,13.6,2),(-29,.12,13.2,1.6)],int(620*q)+60,60.,150); I0.sweep('taproot',rows,sk,360); T=rows; b=Bag(); h=Bag(); tips=[]
    def hang(p,d,L,r0,grav,wob,fur=1.,drop=True,until=None):
        P=[np.array(p,float)]; d=nz(np.array(d,float)[None])[0]; n=max(6,int(L/1.1))
        for k in range(n):
            d=d+r.normal(size=3)*wob+[0,-grav,0]; d/=np.linalg.norm(d); P.append(P[-1]+d*1.1)
            if until is not None and P[-1][1]<until: break
        P=curve(P,len(P)*2); v,f=tube(P,r0*np.linspace(1,.30,len(P))*(1+.08*np.sin(np.arange(len(P))*.9+r.random()*6)),8); b.add(v,f,k=np.full(len(v),r.uniform(0,.5))); m=int(L*11*fur*q)
        if m>3:
            Tn=nz(np.gradient(P,axis=0)); t=r.uniform(.25,.985,m); i=(t*(len(P)-1)).astype(int); D_=nz(np.cross(Tn[i],r.normal(size=(m,3)))); l=r.uniform(.6,2.6,m)*np.minimum(1,(1-t)*4+.2); e=D_*l[:,None]; g=r.normal(size=(m,3))*.25*l[:,None]+[0,-.18,0]*l[:,None]; w0=nz(np.cross(D_,Tn[i]))*.014; c0=P[i]; V=np.stack([c0-w0,c0+w0,c0+e*.5+g*.4-w0*.8,c0+e*.5+g*.4+w0*.8,c0+e+g],1); h.add(V.reshape(-1,3),(np.arange(m)[:,None,None]*5+np.array([[0,1,3,2],[2,3,4,4]])[None]).reshape(-1,4),k=np.zeros(m*5))
        if drop and P[-1][1]>1.5: tips.append(P[-1])
        return P
    for j in range(int(62*max(q,.5))):
        y=r.uniform(-14,104)**1.; i=np.argmin(abs(T[:,0]-y)); a=r.uniform(0,6.28); R=T[i,1]; d=[math.sin(a),r.uniform(-.5,.1),math.cos(a)]; L=r.uniform(10,46)*(1 if y>6 else .5); P=hang([T[i,2]+R*.8*math.sin(a),y,T[i,3]+R*.8*math.cos(a)],d,L,r.choice([.16,.26,.42]),.10,.15)
        for _ in range(r.integers(0,3)): k=r.integers(3,len(P)-2); hang(P[k],nz((r.normal(size=3)+[0,-.6,0])[None])[0],L*.45,.13,.12,.17)
    for j in range(int(58*max(q,.5))):   # threads through the roof
        i=r.integers(len(P0:=c[(c[:,1]>38)&(c[:,2]<60)&(c[:,2]>-110)])); p=P0[i]; hang(p+[0,2,0],[r.normal()*.2,-1,r.normal()*.2],r.uniform(12,64),r.choice([.12,.2,.34]),.06,.10)
    b.obj('hanging',I0.m_thread('hang',(.62,.51,.36),.25)); h.obj('hfur',I0.m_thread('hfur',(.82,.78,.70),.6)); tp=np.array(tips); k=r.random(len(tp))<.62; tp=tp[k]; s=r.uniform(.55,1.35,len(tp)); scatter('tipdrops',drops_lib('td',5,4,440,0.,1.5),B(tp)-np.array([0,0,.25]),s,np.tile([0,1.,0,0],(len(tp),1)),seed=6); np.savez(OUT+'/tips_cave.npz',p=tp,s=s); log('tips',len(tp))
    # daylight comes down through the hole it made; the other light is the one in your hand
    k=bpy.context.scene.view_layers[0]; L=[]; top=area((40,300,-70),(13,0,0),(46,46),E('TOP',9.0e5),(1.,.93,.82),spread=58); top.name='top'; L.append(('day',top)); Xw,Yw=np.meshgrid(np.linspace(-420,420,220),np.linspace(40,330,110),indexing='ij'); Zw=-196+26*fbm(np.stack([Xw,Yw,0*Xw],-1).reshape(-1,3),.012,5,.6,2.1,21).reshape(Xw.shape); mesh('earthwall',B(np.stack([Xw,Yw,Zw],-1).reshape(-1,3)),grid(220,110),so,attrs={'c':('FLOAT_VECTOR',np.tile([1.,.9,.8],(Xw.size,1)))})
    a=np.linspace(-520,520,261); Xo,Zo=np.meshgrid(a,a-20,indexing='ij'); fo=grid(261,261); po=np.stack([Xo,118+0*Xo,Zo],-1).reshape(-1,3); fc=po[fo].mean(1); kh=np.hypot(fc[:,0]-21,fc[:,2]+22)>30+7*fbm(fc,.06,3); ov=Mat('over'); ov=ov.done(ov.n('BsdfTransparent',{0:(*E3('OVER',(.075,.062,.048)),1)})); oo=mesh('over',B(po),fo[kh],ov); oo.visible_camera=False; oo.visible_glossy=False; oo.visible_diffuse=False   # two spans of earth lie on that roof: little gets through but by the root
    rim=area((-104,50,-92),(13,30,0),(34,24),E('RIM',4.2e4),(.50,.72,1.)); L.append(('rim',rim)); rc=D.collections.new('rimrx'); rc.objects.link(D.objects['pool']); rc.collection_objects[0].light_linking.link_state='EXCLUDE'; rim.light_linking.receiver_collection=rc   # the lamp must not look at itself in the water
    for i,(x,y,z) in enumerate(LAMPS if lamps is True else [LAMPS[j] for j in lamps] if lamps else []): L.append((f'l{i}' if lamps is True else f'l{lamps[i]}',area((x,y,z),(x*.35,22,-20),(15,15),E('LAMP',1.15e5),(1.,.74,.44),shape='DISK')))
    return L
def groups(L):
    vl=bpy.context.scene.view_layers[0]
    for n,o in L: vl.lightgroups.add(name=n); o.lightgroup=n
if __name__=='__main__':
    sc=reset(); L=build(E('Q',1.),[int(x) for x in os.environ['L'].split(',')] if os.environ.get('L') else True); W=E('W',640); camera((E('CX',0.),E('CY',27.),E('CZ',196.)),(E('TX',0.),E('TY',25.),0),42,E('F',11.),(13,20,3),W,int(round(W*9/16))); out(OUT+'/'+E('NAME','cave_t')+'.exr',E('SPP',24),E('THR',0.)); log('done')

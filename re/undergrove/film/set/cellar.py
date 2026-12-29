# SET 3. The cellar at seventeen degrees. One glass vessel, one small window, three weeks of light passing over the wall
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else os.path.expanduser('~/claude-blend/assets/re_undergrove/film'))
from parts import *
VX=E('VX',118.); LEVEL=214.
PROF=[(0,2),(60,0),(84,1),(96,8),(103,26),(109,70),(112,120),(110,160),(101,196),(82,226),(56,249),(34,264),(23,277),(19.5,292),(19,322),(24,325),(25,330),(24,335),(19,336)]
def smooth_prof(p,n=260): c=curve([(a,b,0) for a,b in p],n); c[:,0]=np.maximum(c[:,0],0); return c[:,:2]
def m_glass():
    m=Mat('glass'); p=m.obj(); n=m.noise(p,.022,3,.5).outputs[0]; n2=m.noise(m.scaled(p,(.05,.05,.012)),1.,3,.5).outputs[0]; b=m.bsdf(Base_Color=(.93,.985,.955,1),Roughness=.0,IOR=1.50,Transmission_Weight=1.,Normal=m.bump(m.math('ADD',n,m.math('MULTIPLY',n2,.6)),2.4,.22)); lp=m.n('LightPath'); t=m.n('BsdfTransparent',{0:(.88,.94,.91,1)}); return m.done(m.shmix(m.math('MAXIMUM',lp.outputs['Is Shadow Ray'],lp.outputs['Is Diffuse Ray']),b,t))
def m_brew(cloud):
    """young: milky and pale. three weeks on: clear, deep amber"""
    m=Mat('brew'); p=m.obj(); z=m.n('SeparateXYZ',{0:p}).outputs[2]; a=np.array([(.80,.50,.16),(.93,.55,.13)]); c=a[0]*cloud+a[1]*(1-cloud); g=m.bsdf(Base_Color=(*c,1),Roughness=.02+.34*cloud,IOR=1.335,Transmission_Weight=1.); lp=m.n('LightPath'); t=m.n('BsdfTransparent',{0:(*(c**1.4),1)}); s=m.bsdf(Base_Color=(.86,.60,.27,1),Roughness=.3); m.set(s.inputs['Subsurface Weight'],1.); m.set(s.inputs['Subsurface Radius'],(1.,.55,.16)); m.set(s.inputs['Subsurface Scale'],38.); n=m.noise(m.scaled(p,(.018,.018,.030)),1.,5,.6,1.4).outputs[0]; k=m.math('MULTIPLY',m.ramp(m.math('SUBTRACT',n,m.math('MULTIPLY',m.math('SUBTRACT',z,60.),.0011)),.30,.62),min(1.,cloud*1.25)); sh=m.shmix(k,g,s); return m.done(m.shmix(m.math('MAXIMUM',lp.outputs['Is Shadow Ray'],lp.outputs['Is Diffuse Ray']),sh,t))
def m_wall(name='plaster'):
    """old lime wash over stone: patched, stained by damp, scratched"""
    m=Mat(name); p=m.pos(); n=m.noise(p,.0052,8,.62,.6).outputs[0]; n2=m.noise(p,.030,7,.62).outputs[0]; n3=m.noise(p,.35,5,.6).outputs[0]; off=m.ramp(m.math('ADD',n,m.math('MULTIPLY',n2,.22)),.60,.64); col=m.mix(m.ramp(n2,.3,.7),(.36,.315,.25,1),(.52,.47,.385,1)); col=m.mix(m.math('MULTIPLY',m.ramp(m.noise(m.scaled(p,(.010,.010,.0022)),1.,5,.6).outputs[0],.50,.72),.65),col,(.17,.135,.095,1)); col=m.mix(off,col,m.mix(n3,(.13,.095,.065,1),(.24,.185,.13,1))); x_=m.n('SeparateXYZ',{0:p}).outputs[0]; mo=m.math('MAXIMUM',m.ramp(x_,-282.,-322.),m.ramp(x_,350.,388.)); gr=m.noise(p,.75,5,.68).outputs[0]; mor=m.mix(m.ramp(m.math('ADD',m.math('MULTIPLY',n2,.6),m.math('MULTIPLY',gr,.5)),.35,.75),(.050,.038,.027,1),(.150,.118,.084,1)); col=m.mix(m.math('MULTIPLY',mo,.93),col,mor); h=m.math('ADD',m.math('MULTIPLY',n2,5.),m.math('ADD',m.math('MULTIPLY',n3,.6),m.math('MULTIPLY',off,-2.6))); h=m.math('ADD',h,m.math('MULTIPLY',m.math('MULTIPLY',gr,mo),1.6)); return m.done(m.bsdf(Base_Color=col,Roughness=m.mixf(off,.88,.96),Normal=m.bump(h,1.,.9)))
def m_wood(name='oak',dark=1.):
    m=Mat(name); p=m.obj(); q=m.scaled(p,(.0035,.045,.045)); w=m.noise(q,1.,6,.6,1.6).outputs[0]; g=m.noise(m.scaled(p,(.02,.9,.9)),1.,5,.65).outputs[0]; col=m.mix(m.ramp(w,.30,.70),(.030*dark,.019*dark,.011*dark,1),(.115*dark,.070*dark,.038*dark,1)); col=m.mul(col,m.mixf(g,.6,1.3)); s=m.noise(p,.02,4,.6).outputs[0]; return m.done(m.bsdf(Base_Color=col,Roughness=m.mixf(m.ramp(s,.4,.7),.62,.36),Normal=m.bump(m.math('ADD',m.math('MULTIPLY',w,1.4),m.math('MULTIPLY',g,.5)),1.,.7)))
def stones(r,x0,x1,y0,y1,z,mat):
    """a rubble wall: rows of rough blocks proud of the mortar"""
    y=y0; o=[]
    while y<y1:
        h=r.uniform(58,104); x=x0+r.uniform(-60,0)
        while x<x1:
            w=r.uniform(90,220); v,f=ico(6); e=.27; c=np.sign(v)*np.abs(v)**e; c/=np.abs(c).max(0); sd=int(r.integers(1e5)); q0=np.random.default_rng(sd); tl=q0.normal(size=(4,2))*[7,6]; c=c*[w/2-2.5,h/2-2.5,34]; k0=(c[:,0]/w+.5)[:,None]; k1=(c[:,1]/h+.5)[:,None]; c[:,:2]+=(tl[0]*(1-k0)*(1-k1)+tl[1]*k0*(1-k1)+tl[2]*(1-k0)*k1+tl[3]*k0*k1); n=nz(v*[1,1,1.6]); c=c+n*(8*fbm(c,.016,5,.6,2.1,sd))[:,None]+n*(3.6*fbm(c,.06,5,.62,2.1,sd+1))[:,None]-n*(5.5*np.clip(fbm(c,.030,4,.55,2.1,sd+2,ridged=True),0,1)**2)[:,None]+n*(.9*fbm(c,.32,3,.6,2.1,sd+3))[:,None]; ob_=mesh('st',B(c+[x+w/2,y+h/2,z-9+r.uniform(-8,8)]),f,mat); o.append(ob_); x+=w
        y+=h
    return o
def tallies():
    """twenty-one chalk strokes on the beam: four and a bar across. returns quads in the plane of the beam"""
    r=np.random.default_rng(7); q=[]; x=-318.
    for d in range(21):
        g,i=divmod(d,5); X=-322.+g*58
        if i<4: a=np.array([X+i*9.6+r.normal()*.8,284+r.normal()*1.5]); b=np.array([X+i*9.6+r.normal()*1.6,318+r.normal()*2])
        else: a=np.array([X-6.,288+r.normal()*2]); b=np.array([X+35.,315+r.normal()*2])
        q.append((a,b))
    return q
def build(cloud=.0,q=1.,foam=1.,chalk=False):
    r=np.random.default_rng(3); w=bpy.context.scene.world; bg=w.node_tree.nodes['Background']; bg.inputs[0].default_value=(.0035,.0045,.0065,1); bg.inputs[1].default_value=1.
    pl=m_wall(); st=m_lime_dry(); oak=m_wood(); beam=m_wood('beam',.72)
    # back wall in relief
    nx,ny=360,220; X,Y=np.meshgrid(np.linspace(-760,760,nx),np.linspace(-60,620,ny),indexing='ij'); p=np.stack([X,Y,0*X],-1).reshape(-1,3); mo=sm(-270,-330,p[:,0])+sm(340,390,p[:,0]); Z=-262+30*mo+16*(1-.62*mo)*fbm(p,.0042,5,.55,2.1,1)+2.2*mo*fbm(p,.055,5,.6,2.1,8)+4.5*fbm(p,.022,5,.6,2.1,2)+1.1*fbm(p,.12,4,.6,2.1,3); mesh('wall',B(np.stack([p[:,0],p[:,1],Z],1)),grid(nx,ny),pl); stones(r,-760,-300,-60,250,-250,st); stones(r,360,760,-60,640,-250,st)
    # shelf of old oak, two planks and a gap
    def box(x0,x1,y0,y1,z0,z1,mat,seed,nx=160,nz_=24,amp=1.6): a=np.linspace(0,1,nx); pr=[]; 
    def plank(name,x0,x1,y,z0,z1,th,mat,seed,amp=1.5):
        n=260; e=np.array([(z0,y-th),(z0,y-5),(z0+3,y-1.2),(z0+8,y)]+[(z0+8+(z1-z0-16)*t,y) for t in np.linspace(0,1,40)[1:-1]]+[(z1-8,y),(z1-3,y-1.2),(z1,y-5),(z1,y-th)]); X=np.linspace(x0,x1,n); c=np.stack([np.repeat(X[:,None],len(e),1),np.tile(e[:,1],(n,1)),np.tile(e[:,0],(n,1))],-1); d=amp*fbm((c*[.35,1,1]).reshape(-1,3),.03,5,.6,2.1,seed).reshape(n,len(e)); c[...,1]+=d; c[...,2]+=d*.6*np.where(np.arange(len(e))>len(e)-6,1,0); return mesh(name,B(c.reshape(-1,3)),grid(n,len(e))[:,::-1],mat)
    plank('p1',-760,760,0,-255,-62,44,oak,1); plank('p2',-760,760,-1.5,-56,96,44,oak,2); plank('beam',-760,760,336,-262,-236,72,beam,5,2.2) if False else None
    b0=mesh('beam',B(np.array([(x,y,z) for x in np.linspace(-760,760,200) for y,z in((262,-228),(268,-222),(334,-222),(340,-228))],float)+np.stack([0*np.arange(800.),0*np.arange(800.),2.2*fbm(np.array([(x,y,z) for x in np.linspace(-760,760,200) for y,z in((262,-228),(268,-222),(334,-222),(340,-228))],float)*[.3,1,1],.03,4)],1)),grid(200,4),beam)
    if chalk:
        ch=Mat('chalk'); pp=ch.pos(); n=ch.noise(pp,.9,4,.7).outputs[0]; cm=ch.done(ch.shmix(ch.ramp(n,.36,.56),ch.n('BsdfTransparent',{0:(1,1,1,1)}),ch.bsdf(Base_Color=(.78,.76,.70,1),Roughness=1.))); b=Bag()
        for i,(a,c) in enumerate(tallies()): n_=18; t=np.linspace(0,1,n_); P=a[None]*(1-t[:,None])+c[None]*t[:,None]; d=nz((c-a)[None])[0]; s=np.array([-d[1],d[0]]); wd=2.0*(.7+.5*np.sin(t*3.1))*(1+.15*np.sin(t*23+i)); L_=P+s*wd[:,None]*.5+s*(.8*np.sin(t*4+i))[:,None]; R_=P-s*wd[:,None]*.5+s*(.8*np.sin(t*4+i))[:,None]; V=np.concatenate([np.c_[L_,np.full(n_,-219.2)],np.c_[R_,np.full(n_,-219.2)]]); k=np.arange(n_-1); b.add(V,np.stack([k,k+1,k+1+n_,k+n_],1),k=np.full(len(V),i/21.))
        o=b.obj('chalk',cm); o.pass_index=7
    # the vessel
    pr=smooth_prof(PROF); gl=m_glass(); g=link(D.objects.new('jar',None)); co,f,uv=lathe(pr,257); o=mesh('jarO',B(co),f,gl); o.parent=g; n=np.gradient(pr,axis=0); n=nz(np.stack([n[:,1],-n[:,0]],1)); inn=np.stack([np.maximum(0,pr[:,0]-n[:,0]*3.2),pr[:,1]-n[:,1]*3.2],1); inn=inn[(inn[:,1]>2)|(inn[:,0]>1)]; inn[0,0]=0; hi=inn[inn[:,1]>=LEVEL-2]; co,f,uv=lathe(hi,257); o=mesh('jarI',B(co),f[:,::-1],gl); o.parent=g
    lo=inn[inn[:,1]<LEVEL]; R=np.interp(LEVEL,inn[60:-40,1],inn[60:-40,0]); lp=np.concatenate([lo+n[:len(lo)]*0+np.array([.25,0]),[[R+.25,LEVEL],[R-1.,LEVEL-1.1],[R-3.,LEVEL-1.8],[0,LEVEL-1.8]]]); lp[0,0]=0; co,f,uv=lathe(lp,257); o=mesh('brew',B(co),f,m_brew(cloud)); o.parent=g
    # foam ring, lees on the bottom, gas on the glass
    fm=Mat('foam'); fb=fm.bsdf(Base_Color=(.88,.78,.58,1),Roughness=.25); fm.set(fb.inputs['Subsurface Weight'],.8); fm.set(fb.inputs['Subsurface Radius'],(1.,.8,.5)); fm.set(fb.inputs['Subsurface Scale'],2.); fm=fm.done(fb); v,f_=ico(2); fl=coll('foams',[mesh('fo',v,f_,fm)]); N=int((900+7200*foam)*q); a=r.uniform(0,6.28,N); d=R-1.-np.abs(r.normal(size=N))*(2.2+9*foam)*r.random(N)**.5; s=np.minimum(.42*(1-r.random(N)*.985)**(-1/2.2),3.1)*(.55+.45*foam); y=LEVEL-1.8+s*r.uniform(.1,1.4,N)*(.4+1.2*foam*np.exp(-(R-d)/9)); o=scatter('foam',fl,B(np.stack([d*np.cos(a),y,d*np.sin(a)],1)),s,seed=3); o.parent=g
    if cloud<.9:
        lees=Mat('lees'); lb=lees.bsdf(Base_Color=(.62,.46,.26,1),Roughness=.9); lees=lees.done(lb); k=lo[(lo[:,1]<16)]; k=np.concatenate([[[0,14.]],[[60,13.5]],[[86,12.]],[[95,10.5]]]); co,f,uv=lathe(k,129); co[:,1]+=2.4*fbm(co,.05,4); o=mesh('lees',B(co),f,lees); o.parent=g
    N=int(1500*q*(.35+foam)); a=r.uniform(0,6.28,N); y=r.uniform(14,LEVEL-6,N); rr_=np.interp(y,inn[20:-40,1],inn[20:-40,0])-.6; s=np.minimum(.24*(1-r.random(N)*.98)**(-1/2.3),1.25); gm=Mat('gas'); gm=gm.done(gm.bsdf(Base_Color=(1,1,1,1),Roughness=0.,IOR=.75,Transmission_Weight=1.)); v,f_=ico(3); o=scatter('gas',coll('gasl',[mesh('gb',v,f_,gm)]),B(np.stack([rr_*np.cos(a),y,rr_*np.sin(a)],1)),s,seed=4); o.parent=g
    # cork, airlock, cord and tag
    ck=Mat('cork'); p=ck.obj(); n_=ck.noise(p,.28,6,.7).outputs[0]; ck=ck.done(ck.bsdf(Base_Color=ck.mix(ck.ramp(n_,.40,.60),(.16,.085,.04,1),(.46,.29,.16,1)),Roughness=.85,Normal=ck.bump(n_,1.6,.8))); co,f,uv=lathe(np.array([(0,316),(17.6,316),(18.6,336),(20.6,352),(19.8,354),(3.4,354.5),(3.2,354)]),97); o=mesh('cork',B(co),f,ck); o.parent=g
    tb=smooth_prof([(2.4,350),(2.4,372),(3.,376),(8.5,382),(9.6,392),(8.8,404),(4.2,410),(2.6,414),(2.6,424),(4.4,430),(9.2,436),(9.8,446),(9.,452)],120); co,f,uv=lathe(tb,49); o=mesh('lock',B(co),f,gl); o.parent=g
    cd=m_plain_cord(); t=np.linspace(0,2*np.pi*3.,300); v,f=tube(np.stack([24.4*np.cos(t),281+t*.55+.3*np.sin(t*7),24.4*np.sin(t)],1),np.full(300,1.05),7); o=mesh('cord',B(v),f,cd); o.parent=g
    g.location=Vector(B([VX,0,-86])); 
    # company in the dark
    dk=Mat('bottle'); fc=dk.n('LayerWeight',{0:.42}).outputs[1]; dn_=dk.noise(dk.pos(),.05,5,.6).outputs[0]; dst=dk.math('MULTIPLY',dk.ramp(dk.n('SeparateXYZ',{0:dk.n('NewGeometry').outputs['Normal']}).outputs[2],.25,.95),dk.ramp(dn_,.35,.7,.35,.9)); cb=dk.mix(dk.ramp(fc,.55,.96),(.0015,.0035,.0020,1),(.014,.060,.022,1)); cb=dk.mix(dst,cb,(.10,.085,.062,1)); dk=dk.done(dk.bsdf(Base_Color=cb,Roughness=dk.mixf(dk.ramp(dn_,.45,.75),.05,.16),IOR=1.5,Coat_Weight=1.,Coat_Roughness=.03,Coat_IOR=1.5)); bt=smooth_prof([(0,0),(34,0),(37,4),(37.5,30),(37.5,150),(34,182),(22,206),(14.8,226),(14.2,268),(16,270),(16,278),(14,280)],160)
    for i,(x,z,s_) in enumerate(((-205,-176,1.),(-128,-196,.94),(262,-188,1.02),(338,-150,.98))): co,f,uv=lathe(bt*s_,129); o=mesh(f'bot{i}',B(co),f,dk); o.location=Vector(B([x,0,z])); du=0
    dust=dress(clods('dst',6,2,3300),m_soil('dustm',.0)); N=int(5000*q); x=r.uniform(-600,600,N); z=r.uniform(-230,92,N); s=.16*(1-r.random(N)*.98)**(-1/2.1); scatter('dust',dust,B(np.stack([x,s*.4,z],1)),np.minimum(s,1.6),rquat(N,r),np.clip(CLAY[r.integers(0,3,N)]*2.2,0,1),seed=8)
    # light: a small window high on the left. three hours of the same day, the dusk, and an oil lamp nobody put out
    L=[]; sa=sun(np.array([-.66,.50,.56]),E('SUNA',7.),.7,(1.,.76,.48)); sb=sun(np.array([-.20,.52,.83]),E('SUNB',7.),.7,(1.,.80,.56)); L+=[('sunA',sa),('sunB',sb)]
    def panes(o,w,h,t=11.):
        """the light stands behind a window, so its picture in the glass has a cross in it"""
        q=[]; f=[]
        for x0,x1,y0,y1 in((-t/2,t/2,-h/2,h/2),(-w/2,w/2,h*.10-t/2,h*.10+t/2),(-w/2-9,-w/2+4,-h/2,h/2),(w/2-4,w/2+9,-h/2,h/2),(-w/2,w/2,-h/2-9,-h/2+4),(-w/2,w/2,h/2-4,h/2+9)): n=len(q); q+=[(x0,y0,-7),(x1,y0,-7),(x1,y1,-7),(x0,y1,-7)]; f.append((n,n+1,n+2,n+3))
        m=Mat('sash'); m=m.done(m.bsdf(Base_Color=(.012,.010,.008,1),Roughness=.8)); b=mesh('sash',np.array(q,float),np.array(f),m); b.location=o.location; b.rotation_euler=o.rotation_euler; b.visible_camera=False; b.visible_shadow=False
    L.append(('back',area((VX+26,235,-236),(VX,110,-86),(120,150),E('BACK',4.2e4),(1.,.70,.38),spread=150))); L.append(('sky',area((-560,560,420),(VX-60,110,-120),(260,300),E('SKYK',9.0e6),(.56,.70,1.)))); L.append(('lamp',area((-352,140,196),(VX-60,120,-90),(24,24),E('LAMPK',3.2e6),(1.,.55,.22),shape='DISK')))
    panes(dict(L)['sky'],260,300)
    return L
def m_lime_dry():
    m=Mat('rubble'); p=m.pos(); n=m.noise(p,.011,8,.62,.6).outputs[0]; n2=m.noise(p,.09,6,.65).outputs[0]; col=m.mix(m.ramp(n,.32,.68),(.085,.066,.046,1),(.30,.255,.19,1)); rd=m.n('ObjectInfo').outputs['Random']; col=m.mul(col,m.mixf(rd,.58,1.30)); n3=m.noise(p,.55,5,.65).outputs[0]; pit=m.ramp(m.noise(p,.16,4,.55).outputs[0],.60,.70); col=m.mix(m.math('MULTIPLY',pit,.55),col,(.030,.022,.014,1)); h=m.math('ADD',m.math('MULTIPLY',n,9.),m.math('ADD',m.math('MULTIPLY',n2,3.4),m.math('ADD',m.math('MULTIPLY',n3,1.1),m.math('MULTIPLY',pit,-2.2)))); return m.done(m.bsdf(Base_Color=col,Roughness=.9,Normal=m.bump(h,1.,.9)))
def m_plain_cord(): m=Mat('cord'); p=m.obj(); n=m.noise(m.scaled(p,(.5,.5,2.)),1.,4,.6).outputs[0]; return m.done(m.bsdf(Base_Color=m.mix(n,(.20,.14,.075,1),(.50,.39,.24,1)),Roughness=.9,Normal=m.bump(n,.7,.8)))
def groups(L):
    vl=bpy.context.scene.view_layers[0]
    for n,o in L: vl.lightgroups.add(name=n); o.lightgroup=n
if __name__=='__main__':
    sc=reset(); sc.cycles.transmission_bounces=12; sc.cycles.max_bounces=14; c=E('CLOUD',.15); L=build(c,E('Q',1.),E('FOAM',.25)); W=E('W',640); camera((E('CX',0.),E('CY',196.),E('CZ',760.)),(E('TX',0.),E('TY',170.),-90),42,E('F',2.8),(VX,150,0),W,int(round(W*9/16))); out(OUT+'/'+E('NAME','cellar_t')+'.exr',E('SPP',24),E('THR',0.)); log('done')

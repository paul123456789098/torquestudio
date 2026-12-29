# SET 5. A case of twelve on a garden table, from above, sun coming through leaves
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else os.path.expanduser('~/claude-blend/assets/re_undergrove/film'))
import field as F0
from parts import *
P_=59.2; NX,NZ=3,4; CX=E('TCX',118.)
SLOTS=[(CX+(i-(NX-1)/2)*P_,(j-(NZ-1)/2)*P_) for j in range(NZ) for i in range(NX)]
def m_table():
    """weathered pine: silver grey, dark in the grain, ring marks and lichen"""
    m=Mat('table'); p=m.obj(); c=m.attr('c').outputs['Vector']; q=m.scaled(p,(.050,.0030,.05)); w=m.noise(q,1.,7,.62,1.8).outputs[0]; g=m.noise(m.scaled(p,(1.1,.014,1.)),1.,5,.65).outputs[0]; s=m.noise(p,.010,5,.6).outputs[0]; col=m.mix(m.ramp(w,.30,.70),(.030,.024,.019,1),(.150,.122,.094,1)); col=m.mul(col,m.mixf(g,.55,1.35)); col=m.mix(m.math('MULTIPLY',m.ramp(s,.56,.70),.5),col,(.045,.055,.022,1)); col=m.n('VectorMath',{0:col,1:c},operation='MULTIPLY').outputs[0]; crack=m.ramp(m.noise(m.scaled(p,(.24,.0045,1.)),1.,4,.5,.6).outputs[0],.640,.675); col=m.mix(crack,col,(.008,.006,.005,1)); h=m.math('ADD',m.math('MULTIPLY',w,1.1),m.math('ADD',m.math('MULTIPLY',g,.7),m.math('MULTIPLY',crack,-2.2))); return m.done(m.bsdf(Base_Color=col,Roughness=m.mixf(m.ramp(s,.35,.65),.82,.55),Normal=m.bump(h,1.,.8)))
def m_board(name='board',cut=False):
    """kraft board: long fibres, flecks, and flutes on the cut edge"""
    m=Mat(name); p=m.obj(); f=m.noise(m.scaled(p,(.5,.5,.5)),1.,6,.7).outputs[0]; f2=m.noise(m.scaled(p,(2.6,.5,2.6)),1.,4,.6).outputs[0]; sp=m.ramp(m.noise(p,1.4,3,.5).outputs[0],.66,.72); col=m.mix(f,(.30,.185,.095,1),(.44,.29,.165,1)); col=m.mix(m.math('MULTIPLY',sp,.6),col,(.16,.09,.045,1)); return m.done(m.bsdf(Base_Color=col,Roughness=.88,Normal=m.bump(m.math('ADD',m.math('MULTIPLY',f,.5),m.math('MULTIPLY',f2,.35)),.35,.7)))
def panel(name,o,u,v,w,h,th,mat,seed,warp=.8,nu=90,nv=16,flute=True):
    """a sheet of corrugated board: two faces and a wavy edge along the top"""
    o,u,v=(np.array(k,float) for k in(o,u,v)); n=np.cross(u,v); U,V=np.meshgrid(np.linspace(0,w,nu),np.linspace(0,h,nv),indexing='ij'); d=warp*fbm(np.stack([U.ravel(),V.ravel(),0*U.ravel()+seed],1),.012,3,.5).reshape(U.shape)+.10*np.sin(U*2*np.pi/6.4)*0; top=1.0*fbm(np.stack([U.ravel(),0*V.ravel(),0*U.ravel()+seed+3],1),.03,3).reshape(U.shape)*(V/h)**6; out=[]
    for s,fl in((th/2,False),(-th/2,True)): c=o+U[...,None]*u+(V+top)[...,None]*v+(d+s)[...,None]*n; f=grid(nu,nv); out.append(mesh(name+('a' if s>0 else 'b'),B(c.reshape(-1,3)),f[:,::-1] if fl else f,mat))
    k=int(w/.35); x=np.linspace(0,w,k); dd=np.interp(x,np.linspace(0,w,nu),d[:,-1]); tt=np.interp(x,np.linspace(0,w,nu),top[:,-1]); b=Bag(); y=lambda s,z:o+x[:,None]*u+(h+tt-z)[:,None]*v+(dd+s)[:,None]*n
    for s in(th/2-.16,-th/2+.16): A,C_=y(s-.16,0*x),y(s+.16,0*x); i=np.arange(k-1); b.add(np.concatenate([A,C_]),np.stack([i,i+1,i+1+k,i+k],1))
    w_=(th/2-.45)*np.sin(x*2*np.pi/6.4); A,C_=y(w_-.15,0*x+.2),y(w_+.15,0*x+.2); A2=y(w_,0*x+5.); i=np.arange(k-1); b.add(np.concatenate([A,C_]),np.stack([i,i+1,i+1+k,i+k],1)); b.add(np.concatenate([A,A2]),np.stack([i,i+1,i+1+k,i+k],1)); b.add(np.concatenate([C_,A2]),np.stack([i,i+1,i+1+k,i+k],1)); out.append(b.obj(name+'e',mat)); return out
def _tinted(me,mt): c=me.copy(); c.materials.clear(); c.materials.append(mt); return c
def build(q=1.,flav=0,phase=(0,),empty=(),pressed=(),tint_=None):
    """flav 0: bare aluminium lids, tinted later in the page"""
    LIDS={}; r=np.random.default_rng(6); w=bpy.context.scene.world; bg=w.node_tree.nodes['Background']; bg.inputs[1].default_value=E('SKY',.62); W_=Mat.__new__(Mat); W_.m=w; W_.t=w.node_tree; dv=W_.n('TexCoord').outputs['Generated']; q1=W_.noise(dv,3.4,5,.55).outputs[0]; q2=W_.noise(dv,15.,4,.6).outputs[0]; q3=W_.noise(dv,7.,4,.55).outputs[0]; xy_=W_.n('SeparateXYZ',{0:dv}); lv=W_.ramp(W_.math('ADD',W_.math('ADD',W_.math('MULTIPLY',q1,.55),W_.math('ADD',W_.math('MULTIPLY',q2,.45),W_.math('MULTIPLY',q3,.75))),W_.math('ADD',W_.math('MULTIPLY',xy_.outputs[0],-.50),W_.math('MULTIPLY',xy_.outputs[1],.60))),E('LV0',.93),E('LV0',.93)+.09); can_=W_.mix(lv,(.050,.075,.022,1),(1.55,1.70,1.9,1)); lp=W_.n('LightPath'); gl_=W_.ramp(W_.math('ADD',W_.math('ADD',W_.math('MULTIPLY',xy_.outputs[0],E('GX',-1.7)),W_.math('MULTIPLY',xy_.outputs[1],E('GY',1.1))),W_.math('ADD',W_.math('MULTIPLY',W_.noise(dv,2.6,3,.5,.4).outputs[0],1.5),W_.math('MULTIPLY',q3,.30))),E('G0',.52),E('G1',1.22)); gc_=W_.mix(gl_,(.085,.110,.060,1),(1.08,1.20,1.38,1)); W_.set(bg.inputs[0],W_.mix(W_.math('MAXIMUM',lp.outputs['Is Glossy Ray'],lp.outputs['Is Transmission Ray']),gc_,can_))
    tb=m_table(); xs=-420.
    for k in range(9):
        wd=r.uniform(92,118); nx,nz_=44,260; X,Z=np.meshgrid(np.linspace(0,wd-2.6,nx),np.linspace(-330,330,nz_),indexing='ij'); e=np.minimum(X,wd-2.6-X); Y=-123.-2.6*np.exp(-e/1.5)+.9*np.sin(X/wd*np.pi)*r.uniform(-.6,1.)+.7*fbm(np.stack([X.ravel(),0*X.ravel(),Z.ravel()*.15+k*50],1),.05,4).reshape(X.shape)+r.normal()*.8; o=mesh(f'pl{k}',B(np.stack([X,Y,Z],-1).reshape(-1,3)),grid(nx,nz_)[:,::-1],tb,attrs={'c':('FLOAT_VECTOR',np.tile(np.array([1,1,1])*r.uniform(.72,1.25)*(1+.04*r.normal(size=3)),(nx*nz_,1)))}); o.location=Vector(B([xs,0,0])); xs+=wd
    dk=Mat('gap'); dk=dk.done(dk.bsdf(Base_Color=(.004,.004,.003,1),Roughness=1.)); mesh('under',B(np.array([[-900,-150,-900],[900,-150,-900],[900,-150,900],[-900,-150,900]],float)),np.array([[0,3,2,1]]),dk)
    # the tray: a floor, four walls, a lip folded in
    bd=m_board(); W,Z_=NX*P_+5,NZ*P_+5; x0,z0=CX-W/2,-Z_/2; h=74.; y0=-122.; 
    mesh('floor',B(np.array([[x0,y0+1,z0],[x0+W,y0+1,z0],[x0+W,y0+1,z0+Z_],[x0,y0+1,z0+Z_]],float)),np.array([[0,3,2,1]]),bd)
    panel('wN',(x0,y0,z0),(1,0,0),(0,1,0),W,h,3.6,bd,1); panel('wS',(x0+W,y0,z0+Z_),(-1,0,0),(0,1,0),W,h,3.6,bd,2); panel('wE',(x0+W,y0,z0),(0,0,1),(0,1,0),Z_,h+7,3.6,bd,3); panel('wW',(x0,y0,z0+Z_),(0,0,-1),(0,1,0),Z_,h+7,3.6,bd,4)
    al=m_metal('trayal',(.91,.905,.89),.24); dkal=m_can(1); z=np.load(GEO+'/panel_closed_hi.npz'); zt=np.load(GEO+'/tab.npz'); lm=m_metal('lid0',(.93,.93,.93),.17,.5); LM={f:m_lid(f,.17) for f in set(flav)} if isinstance(flav,(list,tuple)) else {}; wall=np.array(PR['outer']); up=wall[wall[:,1]>96]; meshes={}
    def lib(nm,co,f,mt,uv=None): meshes[nm]=mesh('L'+nm,B(co),f,mt,uv=uv); meshes[nm].hide_render=True; return meshes[nm]
    co,f,uv=lathe(up,257); uv[:,1]/=H; lib('b',co,f,dkal,uv); co,f,uv=lathe(np.array(PR['seam']),257); lib('s',co,f,al); co,f,uv=lathe(np.array(PR['ring']),257); lib('r',co,f,al); lib('p',z['co']+[0,PR['panelY'],0],z['tri'],lm); lib('t',zt['co']+[0,PR['panelY']+.62,0],zt['tri'],m_metal('traytab',(.90,.895,.88),.18)); ob=[]
    ra=np.random.default_rng(61); ANG=ra.uniform(-.5,.5,12)+E('ROT',.35); ANG[4]=-.355; J=ra.normal(size=(12,4))   # the same turn at any density, and the fifth lies exactly as the last can of the row stood
    for k,(x,zz) in enumerate(SLOTS):
        if k in empty: continue
        a=float(ANG[k]); g=link(D.objects.new(f'c{k}',None)); g.location=Vector(B([x+J[k,0]*.25*(k!=4),-121.-H*0+0,zz+J[k,1]*.25*(k!=4)])); g.rotation_euler=(J[k,2]*.004*(k!=4),J[k,3]*.004*(k!=4),a)
        for nm,m in meshes.items(): dt=m.data; dt=(LIDS.setdefault(flav[k],_tinted(m.data,LM[flav[k]])) if nm=='p' and LM else dt); o=link(D.objects.new(f'c{k}{nm}',dt)); o.parent=g; o.pass_index=k+1+(20 if nm=='p' else 40 if nm=='t' else 0); 
        g.scale=(1,1,1); ob.append(g)
        n=int(r.integers(8,26)*q)+2; R=25.2*np.sqrt(r.random(n)); t=r.uniform(0,6.28,n); s=np.minimum(.35*(1-r.random(n)*.96)**(-1/2.),1.9); d=scatter(f'ld{k}',drops_lib(f'lid{k}',4,4,700+k,0,.42) if k<3 else D.collections[f'lid{k%3}'],B(np.stack([R*np.cos(t),np.full(n,PR['panelY']+.10),R*np.sin(t)],1)),s,quat_z(np.tile([0,0,1.],(n,1)),r=r),seed=k); d.parent=g
    # what the tree let fall: leaves, a few chicory petals, crumbs of bark
    lf=simple_leaf(); L=leaf_lib(lf); n=int(46); x=r.uniform(-330,330,n); zz=r.uniform(-215,215,n); k=(np.abs(x-CX)>W/2+16)|(np.abs(zz)>Z_/2+14); x,zz=x[k],zz[k]; n=len(x); s=r.uniform(9,25,n); scatter('leaves',L,B(np.stack([x,-121.+s*.06,zz],1)),s,qmul(quat_z(np.stack([r.normal(size=n)*.16,r.normal(size=n)*.16,np.ones(n)],1),spin=np.zeros(n)),quat_z(np.tile([0,0,1.],(n,1)),r=r)),np.array([(.9,.8,.5),(.55,.75,.35),(1.3,.7,.25),(.7,.5,.3)])[r.integers(0,4,n)]*(1+.2*r.normal(size=(n,1))),seed=5)
    cr=dress(clods('tcr',6,3,3700,'flake'),m_soil('tcrm',.0)); n=900; x=r.uniform(-340,340,n); zz=r.uniform(-220,220,n); k=(np.abs(x-CX)>W/2+4)|(np.abs(zz)>Z_/2+4); s=np.minimum(.30*(1-r.random(n)*.98)**(-1/2.),3.2); scatter('crumbs',cr,B(np.stack([x[k],-122.4+s[k]*.3,zz[k]],1)),s[k],rquat(k.sum(),r),CLAY[r.integers(0,3,k.sum())]*1.6,seed=7)
    # a branch between the sun and the table; each phase is the same branch a breath later
    S=np.array([-.52,.80,-.30]); S/=np.linalg.norm(S); up_=np.array([0,1,0]); a=nz(np.cross(S,up_)[None])[0]; b=np.cross(a,S); LG=[]; n=2300; u=r.normal(size=(n,2))*[620,430]+[60,0]; cl=r.uniform(-900,900,(60,2))*[1,.6]; u=np.where(r.random((n,1))<.78,cl[r.integers(0,60,n)]+r.normal(size=(n,2))*70,u); dd=r.uniform(1100,1900,n); hid=Mat('gobo'); hid=hid.done(hid.n('BsdfTranslucent',{0:(.10,.16,.03,1)})); v=np.array([[0,-1,0],[.26,-.5,0],[.40,0,0],[.28,.5,0],[0,1,0],[-.28,.5,0],[-.40,0,0],[-.26,-.5,0]],float); lm_=mesh('gl',v,np.array([[0,1,2,3],[0,3,4,5],[0,5,6,7]]),hid,smooth=False); gc=coll('gobol',[lm_]); pos=np.array([0,-20,0])+S*dd[:,None]+a*u[:,:1]+b*u[:,1:]; gs=scatter('gobo',gc,B(pos),r.uniform(34,66,n),seed=2); gs.visible_camera=False; gs.visible_diffuse=False; gs.visible_glossy=False
    for ph in phase: d=S+a*(.021*ph)+b*(.013*ph); s_=sun(d/np.linalg.norm(d),E('TSUN',7.),.9,(1.,.86,.66)); LG.append((f's{ph}',s_))
    LG.append(('card',area((-200,520,-520),(CX,-80,0),(420,300),E('TCARD',1.5e6),(1.,.96,.9)))); return LG
def simple_leaf():
    m=Mat('fallen'); c=m.attr('c',True).outputs['Vector']; u=m.uv(); x=m.n('SeparateXYZ',{0:u}); n=m.noise(m.obj(),2.2,5,.6).outputs[0]; d=m.math('ABSOLUTE',x.outputs[0]); v=m.math('ABSOLUTE',m.math('SINE',m.math('ADD',m.math('MULTIPLY',x.outputs[1],26.),m.math('MULTIPLY',d,-22.)))); vein=m.math('MAXIMUM',m.ramp(d,.035,.0),m.math('MULTIPLY',m.ramp(v,.16,.0),.5)); col=m.mix(n,(.10,.075,.022,1),(.24,.17,.045,1)); col=m.mix(vein,col,(.34,.26,.10,1)); col=m.n('VectorMath',{0:col,1:c},operation='MULTIPLY').outputs[0]; b=m.bsdf(Base_Color=col,Roughness=.5,Normal=m.bump(m.math('ADD',m.math('MULTIPLY',vein,-.6),n),.02,.6)); return m.done(m.shmix(.25,b,m.n('BsdfTranslucent',{0:m.mul(col,1.4)})))
def leaf_lib(mt,n=6):
    o=[]
    for i in range(n):
        r=np.random.default_rng(810+i); t=np.linspace(0,1,34); w=np.linspace(-1,1,13); T,W_=np.meshgrid(t,w,indexing='ij'); wd=.36*np.sin(np.clip(T,0,1)**.8*np.pi)**.85*(1+.05*np.sin(T*70+i))+.012; x=W_*wd+.10*np.sin(T*2.4+i)*r.uniform(-1,1); y=T*2-1; z=.20*np.abs(W_)**1.5*wd*r.uniform(-.5,1.6)+.16*np.sin(T*3+i)*r.uniform(-.4,1.)+.03*fbm(np.stack([x.ravel(),y.ravel(),0*x.ravel()+i],1),3.,3).reshape(x.shape); o.append(mesh(f'fl{i}',np.stack([x,y,z],-1).reshape(-1,3),grid(34,13),mt,uv=np.stack([W_.ravel(),T.ravel()],1)))
    return coll('fallenl',o)
def groups(L):
    vl=bpy.context.scene.view_layers[0]
    for n,o in L: vl.lightgroups.add(name=n); o.lightgroup=n
if __name__=='__main__':
    sc=reset(); L=build(E('Q',1.),E('FL',0),[int(x) for x in os.environ.get('PH','0').split(',')]); W=E('W',640); camera((E('CX',6.),E('CY',640.),E('CZ',96.)),(6,-20,6),42,E('F',5.6),(CX,28,0),W,int(round(W*9/16))); out(OUT+'/'+E('NAME','tray_t')+'.exr',E('SPP',24),E('THR',0.)); log('done')

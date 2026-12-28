# THE JOINT BETWEEN TWO SHOTS: a wire tray packed with patch leads passes close to the lens. Alpha outside, light from above and below kept apart
import sys,os; sys.path.insert(0,os.path.expanduser('~/claude-blend/assets/re_sonde/film') if os.path.isdir(os.path.expanduser('~/claude-blend')) else '/home/claude/work/film')
from fx import *
import racks,random,numpy as np
g_=globals(); W_=g_.get('W',1440); H_=g_.get('H',178); S_=g_.get('S',48); TAG=g_.get('TAG','tr')
import fx as _fx; _fx.G_BORDER=g_.get('BORDER')
VW_=2562.; L_=2960.; K_=62; YF=-150.                      # width in view, length of the leads, stations, front wall
def pack(rad,seed=3,it=260):
    """leads settle into the tray: smooth paths, no two through each other"""
    r=np.random.default_rng(seed); n=len(rad); x=np.linspace(-L_/2,L_/2,K_); P=np.zeros((n,K_,2),np.float32); y0=r.uniform(-140,140,n); z0=r.uniform(20,190,n)
    for i in range(n):
        a=r.uniform(16,52)*(3.2/rad[i])**.5; l1,l2=r.uniform(1100,2600),r.uniform(480,980); P[i,:,0]=y0[i]+a*np.sin(6.283*x/l1+r.uniform(0,6.3))+a*.32*np.sin(6.283*x/l2+r.uniform(0,6.3)); P[i,:,1]=z0[i]+14*np.sin(6.283*x/l1+r.uniform(0,6.3))
    I,J=np.triu_indices(n,1); R=(rad[I]+rad[J]+.12)[:,None]; wi=(rad[J]**2/(rad[I]**2+rad[J]**2))[:,None]
    for t in range(it):
        P[...,1]-=1.5 if t<it*.6 else .5
        d=P[I]-P[J]; q=np.sqrt((d*d).sum(-1))+1e-4; ov=np.maximum(R-q,0); m=ov.any(1)
        if m.any():
            f=d[m]/q[m][...,None]*ov[m][...,None]*.62; np.add.at(P,I[m],f*wi[m][...,None]); np.add.at(P,J[m],-f*(1-wi[m][...,None]))
        lap=P[:,2:]+P[:,:-2]-2*P[:,1:-1]; k=.16 if t<it*.75 else .28; P[:,1:-1]+=lap*k*np.clip(rad/4,.6,1.6)[:,None,None]
        y,z=P[...,0],P[...,1]; rr_=rad[:,None]; fy,fz=-88.,82.
        a=y+rr_-fy; b=fz+rr_-z; ins=(a>0)&(b>0); side=ins&(a<b); y[side]-=a[side]; top=ins&~side; z[top]+=b[top]
        np.clip(y,YF+3+rr_,150-3-rr_,out=y); np.maximum(z,rr_+2.6,out=z)
    return x,P
def tubes(name,items,mt,sides=12):
    """many round leads as one mesh, straight from arrays (mm)"""
    V=[];F=[];b=0
    for pts,r in items:
        p=np.asarray(pts,np.float64); r=np.broadcast_to(np.asarray(r,np.float64),(len(p),)); t=np.gradient(p,axis=0); t/=np.linalg.norm(t,axis=1)[:,None]; up=np.array([0,0,1.]) if abs(t[0,2])<.8 else np.array([0,1.,0]); s=np.zeros_like(p); u=np.zeros_like(p)
        for i in range(len(p)): a=np.cross(t[i],up); a/=np.linalg.norm(a)+1e-9; up=np.cross(a,t[i]); s[i]=a; u[i]=up
        a=np.linspace(0,2*np.pi,sides,endpoint=False); ring=p[:,None]+(s[:,None]*np.cos(a)[None,:,None]+u[:,None]*np.sin(a)[None,:,None])*r[:,None,None]; V.append(ring.reshape(-1,3)); m=len(p); j=np.arange(m-1)[:,None]*sides; k=np.arange(sides)[None]; k2=(k+1)%sides; F.append((np.stack([j+k,j+k2,j+sides+k2,j+sides+k],-1).reshape(-1,4)+b)); b+=m*sides
    V=np.concatenate(V)*U; F=np.concatenate(F); me=D.meshes.new(name); me.vertices.add(len(V)); me.vertices.foreach_set('co',V.astype(np.float32).reshape(-1)); me.loops.add(len(F)*4); me.loops.foreach_set('vertex_index',F[:,::-1].reshape(-1).astype(np.int32)); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(0,len(F)*4,4,dtype=np.int32)); me.update(calc_edges=True); me.polygons.foreach_set('use_smooth',np.ones(len(F),bool)); me.materials.append(MATS[mt]); return link(D.objects.new(name,me))
def smooth(P,k=5):
    """points -> dense spline"""
    P=np.asarray(P,np.float64); n=len(P); q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]); o=[]
    for j in range(k):
        t=j/k; a,b,c,d=q[:-3],q[1:-2],q[2:-1],q[3:]; o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    o=np.stack(o,1).reshape(-1,P.shape[1]); return np.vstack([o,P[-1]])
def flat(txt,size,mt,font='SG500.ttf',align='LEFT'):
    cu=D.curves.new('t','FONT'); cu.body=txt; cu.font=D.fonts.load(HERE+'/'+font); cu.size=size*U; cu.align_x=align; cu.fill_mode='FRONT'; cu.resolution_u=4; o=D.objects.new('t',cu); link(o); bpy.context.view_layer.update(); me=D.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); D.objects.remove(o); me.materials.clear(); me.materials.append(MATS[mt]); return me
def build(seed=3):
    r=np.random.default_rng(seed); rn=random.Random(seed); cable('caqua',(.035,.34,.36)); cable('cviolet',(.13,.05,.22)); surf('zinc',(.62,.63,.62),.36,1,smudge=.16,scr=.5,dust=.55,finger=.1,tile=180); surf('loom',(.80,.125,.012),.42,smudge=.08,dust=.45,tile=200); surf('tagw',(.80,.79,.74),.5,smudge=.06,dust=.2,tile=80); surf('inkk',(.03,.03,.03),.6); surf('fillr',(.010,.010,.011),.7)
    kinds=[(3.1,'cblack',36),(3.1,'cgrey',26),(3.1,'cblue',30),(3.1,'corange',24),(3.1,'cwhite',12),(3.8,'cblack',14),(3.8,'cgrey',10),(3.8,'cblue',8),(1.7,'cyellow',20),(1.7,'caqua',14),(5.6,'cblack',9),(5.6,'cgrey',5),(8.,'cblack',3),(12.,'loom',4)]
    rad=[];mt=[]
    for a,b,c in kinds: rad+=[a]*c; mt+=[b]*c
    o=r.permutation(len(rad)); rad=np.array(rad,np.float32)[o]; mt=[mt[i] for i in o]; x,P=pack(rad,seed); B={}
    for i,m in enumerate(mt):
        p=smooth(np.stack([x,P[i,:,0],P[i,:,1]],-1),5); q=rad[i]
        if m=='loom': p=smooth(p,16); s=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]); q=11.2+.95*np.tanh(3.2*np.sin(s/4.6*6.283))
        B.setdefault(m,[]).append((p,q))
    for m,l in B.items(): tubes('lead_'+m,l,m,28 if m=='loom' else 12)
    G=Group('fil'); G.add(box(L_,236,80,4,2,(0,32,42)),'fillr'); G.build()
    # the tray itself: welded wire
    Z=[]; ln=lambda y,z,d:Z.append((np.array([[a,y,z] for a in np.linspace(-L_/2,L_/2,24)]),d))
    for z,d in((1.,2.4),(32,2.4),(64,2.4),(107,2.9)): ln(YF,z,d); ln(150,z,d)
    for y in(-100,-50,0,50,100): ln(y,-2.4,2.4)
    n=int(L_//100)
    for k in range(n+1):
        a=-L_/2+20+k*100+rn.uniform(-.6,.6); Z.append((smooth(np.array([[a,YF-4.8,109.5],[a,YF-4.8,70],[a,YF-4.8,20],[a,YF-4.4,2],[a,YF+1.,-5.6],[a,YF+14,-7.2],[a,-60,-7.2],[a,60,-7.2],[a,136,-7.2],[a,150,-5.6],[a,154.8,2],[a,154.8,20],[a,154.8,109.5]]),5),2.4))
    tubes('wire',Z,'zinc',14); G=Group('fix_')
    for a in(-742,512,1190): 
        G.add(plate([rr(74,46,3,a,32,4)],2.2,.5,2,'XZ',(0,YF-7.4,0)),'zinc'); 
        for s in(-1,1): G.add(cyl(6.4,5,.6,6,'Y',(a+s*24,YF-11,32)),'steel'); G.add(cyl(3.2,9,.4,16,'Y',(a+s*24,YF-12,32)),'steel')
    # slack: leads that spill over the edge and come back
    S={}; sw=[(-1190,300,-34,'corange',3.1),(-1010,520,-78,'cblue',3.1),(-930,350,-52,'cblack',3.8),(-560,260,18,'cgrey',3.1),(-420,460,-88,'corange',3.1),(-330,300,-60,'cwhite',3.1),(-60,240,-22,'cblack',5.6),(150,420,-70,'cgrey',3.8),(230,250,-36,'cblue',3.1),(560,500,-92,'cblack',3.1),(660,330,-66,'corange',3.1),(840,240,-28,'cyellow',1.7),(1010,330,-58,'cblue',3.8),(1090,240,-20,'cgrey',3.1)]
    for i,(a,w,zb,m,q) in enumerate(sw):
        y=YF-11-q-(i%4)*7.4; j=lambda k=5:rn.uniform(-k,k); hz=[-.5,-.47,-.44,-.36,-.2,0,.2,.36,.44,.47,.5]; hy=[-62,-118,y+16,y,y-1,y-2,y-1,y,y+16,-118,-62]; hh=[112,125,120,86,(zb+20)*.6+8,zb,(zb+20)*.6+8,86,120,125,112]
        S.setdefault(m,[]).append((smooth(np.array([[a+w*h+j(7),b+j(1.2),c+j(4)] for h,b,c in zip(hz,hy,hh)]),9),q))
    for a,w,h,m,q in((-1130,420,172,'cblue',3.1),(-700,300,168,'corange',3.1),(-210,380,184,'cgrey',3.8),(330,300,170,'cblack',3.8),(760,440,186,'corange',3.1),(1080,260,166,'cwhite',3.1)):
        y=rn.uniform(-90,-20); S.setdefault(m,[]).append((smooth(np.array([[a-w*.5,y+20,110],[a-w*.42,y+6,h-34],[a-w*.24,y,h-8],[a,y-4,h],[a+w*.26,y+2,h-10],[a+w*.43,y+10,h-36],[a+w*.5,y+24,108]]),9),q))
    # whole bundles that hang together, tied every so often
    for a,w,zb,m,n in((-1290,430,-46,'cblue',7),(-690,380,-30,'cgrey',7),(420,520,-54,'cblack',7),(940,430,-40,'corange',7)):
        y=YF-30; hz=[-.5,-.47,-.44,-.36,-.2,0,.2,.36,.44,.47,.5]; hy=[-70,-118,y+14,y-4,y-6,y-7,y-6,y-4,y+14,-118,-70]; hh=[118,134,128,88,(zb+20)*.6+8,zb,(zb+20)*.6+8,88,128,134,118]; c=smooth(np.array([[a+w*h,b_,c_] for h,b_,c_ in zip(hz,hy,hh)]),9); t=np.gradient(c,axis=0); t/=np.linalg.norm(t,axis=1)[:,None]; e1=np.cross(t,np.array([0,1.,0])); e1/=np.linalg.norm(e1,axis=1)[:,None]+1e-9; e2=np.cross(t,e1); s_=np.linspace(0,1,len(c))
        for i in range(n):
            R=0 if i==0 else 6.35; th=i*2*np.pi/6+s_*2.2+a; S.setdefault(m if i!=3 else 'cwhite',[]).append((c+e1*(np.cos(th)*R)[:,None]+e2*(np.sin(th)*R)[:,None],3.1))
        for f in(.27,.5,.73):
            k=int(f*(len(c)-1)); M=Matrix.Translation(Vector(c[k])*U)@Matrix.Rotation(-math.atan2(t[k][2],t[k][0]),4,'Y'); G.add(lathe([(9.6,-7),(10.4,-7),(10.4,7),(9.6,7)],28,'X',(0,0,0),False),'rubber',M)
    for c,(a,z,m,q,rr0) in enumerate(((-118,44,'cyellow',1.6,66),(1262,38,'caqua',1.6,62))):          # a coil of spare fibre
        for k in range(9): u=np.linspace(0,2*np.pi,72); R=rr0+rn.uniform(-6,6); dx,dz=rn.uniform(-3,3),rn.uniform(-4,4); S.setdefault(m,[]).append((np.stack([a+dx+np.cos(u)*R*1.0,YF-13-k*2.6+rn.uniform(-1,1)+1.6*np.sin(u*2+k),z+dz+np.sin(u)*R*1.12],-1),q))
        for t in(.6,2.5,4.4): M=Matrix.Translation(Vector((a+math.cos(t)*rr0,YF-24,z+math.sin(t)*rr0*1.12))*U)@Matrix.Rotation(-t,4,'Y'); G.add(box(22,30,9,3,3,(0,0,0)),'cblack',M)
    for m,l in S.items(): tubes('slack_'+m,l,m,16)
    # paper flags on some of them
    fl=[(-1012,-78,'ledger-db 07','cblue',5),(-421,-88,'payments 03','corange',-7),(562,-92,'edge 11','cblack',4),(150,-70,'auth 02','cgrey',-3),(1012,-58,'cart 09','cblue',8)]
    for i,(a,z,s,m,an) in enumerate(fl):
        k=[j for j,q in enumerate(sw) if q[2]==z][0]; y=YF-11-sw[k][4]-(k%4)*7.4-2-sw[k][4]-.7; M=Matrix.Translation(Vector((a+rn.uniform(-20,20),y,z-1))*U)@Matrix.Rotation(math.radians(an),4,'Y'); G.add(box(48,.45,17,.2,1,(0,0,-3.2)),'tagw',M); t=link(D.objects.new('tg',flat(s,7.4,'inkk','SG600.ttf','CENTER'))); t.matrix_world=M@Matrix.Translation(Vector((0,-.32,-5.8))*U)@Matrix.Rotation(math.pi/2,4,'X')
    G.build(angle=40)
if g_.get('RUN',1):
    reset(); racks.mats(); build(); s=bpy.context.scene; s.render.film_transparent=True
    a=area((0,-260,1250),(0,-60,60),(4200,760),3600.,(1,1,1)); b=area((0,-420,-1150),(0,-120,20),(4200,620),2300.,(1,1,1)); c=area((-700,-1500,520),(0,-140,50),(3600,900),900.,(1,1,1)); e=area((700,-1500,-320),(0,-140,30),(3600,700),620.,(1,1,1)); group('top',[a,c]); group('low',[b,e])
    zc=g_.get('ZC',34.); o=lens((0,-9000,zc),(0,YF,zc),36*(9000+YF)/VW_,.95,focus=(0,YF+34,zc))
    out=g_.get('OUT') or (os.path.expanduser('~/claude-blend/out/re_sonde/film/') if MAC else '/home/claude/work/film/out/')
    if g_.get('PLATE'): expose(out+TAG,W_,H_,S_,depth=False,**g_.get('SH',{}))
    else: s.render.film_transparent=False; shoot(out+TAG+'.exr',W_,H_,S_,**g_.get('SH',{}))

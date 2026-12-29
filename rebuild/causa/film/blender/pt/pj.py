# the same coast for a tall picture: the lens is the same, the camera is turned on its side, and the stones stand for it
PT=.31 # half the width of the picture, as a tangent
PLENS=18./PT; W,H=CFG.get('w',896),CFG.get('h',1792)
def pcam(loc,yaw=0.,focus=24.,fstop=4.,horizon=.655): return camera(loc,lens=PLENS,focus=focus,fstop=fstop,horizon=horizon,W=W,H=H,yaw=yaw)
def cr(P,k):
    P=np.array(P,float); x=P[:,0]; m=np.gradient(P[:,1:],x,axis=0); i=int(np.clip(np.searchsorted(x,k)-1,0,len(x)-2)); h=x[i+1]-x[i]; t=(k-x[i])/h; t2,t3=t*t,t*t*t; return (2*t3-3*t2+1)*P[i,1:]+(t3-2*t2+t)*h*m[i]+(-2*t3+3*t2)*P[i+1,1:]+(t3-t2)*h*m[i+1]
def steel():
    M=Mt('steelp'); b=M.n('ShaderNodeBsdfPrincipled'); P=M.obj(); M.put(b.inputs['Base Color'],M.mix(M.ramp(M.noise(P,2.4,5,.7),.45,.62),lin('#4b4a48'),lin('#6e4a30'))); b.inputs['Metallic'].default_value=.45; b.inputs['Roughness'].default_value=.55; M.l(b.outputs[0],M.o.inputs[0]); return M.m
def stick(co,fa,a,b,k):
    a,b=np.array(a,float),np.array(b,float); d=b-a; d/=np.linalg.norm(d); u=np.cross(d,[0,1,0] if abs(d[1])<.9 else [1,0,0]); u/=np.linalg.norm(u); v=np.cross(d,u); n=len(co)*16; t=np.linspace(0,2*np.pi,8,endpoint=False); q=(np.cos(t)[:,None]*u+np.sin(t)[:,None]*v)*k; co.append(np.concatenate([a+q,b+q])); fa.append(np.array([[n+i,n+(i+1)%8,n+8+(i+1)%8,n+8+i] for i in range(8)]))
def mast(lines,x0,y,z1,E,ink,pid=3,lead=1.0,posts=None,foot=-.2,w=None,name='mast',dp=.16): # a sign on a scaffold that stands in the water: lines from the top down
    out=[]; zz=[z1-E*.74-i*E*lead for i in range(len(lines))]; X1=x0
    for t,z in zip(lines,zz):
        q=letters(t,AS+'culture-500.otf',E,dp,ink,bevel=.008,res=10); q.location=(x0,y,z); q.rotation_euler=(math.pi/2,0,0); q.pass_index=pid; bpy.context.view_layer.update(); X1=max(X1,x0+q.dimensions[0]); out.append(q)
    X1=w and x0+w or X1; co=[];fa=[]; P=posts or np.linspace(x0+.35,X1-.35,4)
    for z in zz:
        for q in (.10,.44): stick(co,fa,(x0-.1,y+.20,z+E*q),(X1+.1,y+.20,z+E*q),.035)
    top=zz[0]+E*.80
    for x in P: stick(co,fa,(x,y+.28,foot),(x,y+.28,top),.065); stick(co,fa,(x,y+2.6,foot),(x,y+2.6,top*.62),.055); stick(co,fa,(x,y+2.6,top*.62),(x,y+.28,top*.96),.045)
    P=list(P); L=[foot+.4+(top*.62-foot-.4)*i/4 for i in range(5)]
    for i,(a,b) in enumerate(zip(L,L[1:])):
        for x in P: stick(co,fa,(x,y+.28,b if i%2 else a),(x,y+2.6,a if i%2 else b),.030)
        for u,v in zip(P,P[1:]): stick(co,fa,(u,y+.28,a if i%2 else b),(v,y+.28,b if i%2 else a),.026)
        stick(co,fa,(P[0],y+.28,b),(P[-1],y+.28,b),.035)
    o=obj(name,mesh(name,np.concatenate(co),np.concatenate(fa)),steel()); o.pass_index=pid; return out
def look(cam,lo,lk,roll=0.):
    lo,lk=Vector(lo),Vector(lk); d=lk-lo; cam.location=lo; cam.rotation_euler=(math.pi/2+math.atan2(d.z,math.hypot(d.x,d.y)),0,-math.atan2(d.x,d.y)); cam.rotation_euler.rotate_axis('Z',math.radians(roll))
def steles(): # the avenue is narrower: the stones stand close to the way of the wheel and look at it
    AVE[:]=[(58.5,28.6,-80.),(66.5,19.4,-100.),(75.,28.8,-80.),(83.5,19.2,-100.),(92.,29.,-81.)]
    global hang,mark; h0,m0=hang,mark; sh=iter([.10,-.50,.83,-.73,1.]) # every name keeps to the inner side of its stone: in a narrow window it is read whole
    def hang(o,base,x,z,out): h0(o,base,x+(next(sh,0.) if z==4.6 else 0.),z,out)
    def mark(poly,width,depth,mat): return m0(poly,3.1 if width==3.6 else width,depth,mat)
def sign_p(ink):
    x=49.5; V,F=load('beam',2.); b=obj('signbeam',mesh('signbeam',V*np.array([.50,.8,.9]),F),paint('orange2','#d9561a',6.)); b.matrix_world=base(x,24.,6.6,-90.); b.pass_index=3
    V,F=load('dom',1.)
    for i,y in enumerate((18.6,29.4)): V2=V.copy(); V2[:,0]*=1.15/5.2; V2[:,1]*=1.15/1.1; m=concrete('leg%d'%i,'#b9892c','#d8b468','#80591c',15.+i,k=1.4,tide=1.,board=.33,cloud=.42,bk=.6); o=obj('leg%d'%i,mesh('leg%d'%i,V2,F),m); o.matrix_world=base(x,y,5.81,-90.); o.pass_index=3
    E_=1.42; B=base(x-.42,24.,6.6,-90.); FT=AS+'culture-500.otf'
    for t,l in (('Backed by the',1),('world\u2019s best',0)): q=letters(t,FT,E_,.12,ink,align='CENTER',bevel=.006,res=10); q.matrix_world=B@Matrix.Translation((0,0,.36+E_*.98*l))@Matrix.Rotation(math.pi/2,4,'X'); q.pass_index=3
    r=rods([(-4.7,4.7,[.36+E_*h for h in (.10,.42,1.08,1.40)],.36+E_*1.62)],r=.026); r.matrix_world=B
PSW,PSH=7.0,12.6 # the first slab is as tall as a house and carries a tall screen
def slabs_p(ink):
    global SH; SH=PSH; V1,F1=load('dom',1.); V2,F2=load('keat',1.); out=[]; FT=AS+'culture-500.otf'
    for i in range(SN):
        V,F=(V1*np.array([PSW/5.2,1.,PSH/9.5]),F1) if i==0 else (V2,F2) if i==SN-1 else (V1*(np.array([1.,1.,1.]) if i%2 else np.array([-1.,-1.,1.])),F1); hh=SH if i==0 else DH
        t=TINT.get(i) or (PALE['base'],PALE['pale'],PALE['dark']); m=concrete('slab%d'%i,t[0],t[1],t[2],21.+i*1.7,k=1.5,tide=.7 if i==0 else None,board=.36,cloud=.5,wear=.8,bk=.45); o=obj('slab%d'%i,mesh('slab%d'%i,V,F),m); o.pass_index=20+i; parts=[(o,Matrix.Translation((0,0,hh)))]
        if i==0:
            w_,h_=3.2,9.75; me=mesh('scr',[(-w_,0,0),(w_,0,0),(w_,0,h_),(-w_,0,h_)],[(0,1,2,3)],smooth=False); u=me.uv_layers.new(name='UV'); u.data.foreach_set('uv',np.array([0,0,1,0,1,1,0,1],f32)); q=obj('screen',me,screen_mat()); q.pass_index=20; parts.append((q,Matrix.Translation((0,-SD/2-.03,.60))))
            for l,tx in enumerate(('One platform for your entire','financial operations.')): h=letters(tx,FT,.62,.07,ink,align='LEFT',bevel=.005,res=8); h.pass_index=20; parts.append((h,Matrix.Translation((-3.17,-SD/2-.035,SH-.98-.62*l))@Matrix.Rotation(math.pi/2,4,'X')))
        else:
            up=(4.3,3.2) if i==SN-1 else (6.7,5.62) if i==1 else (7.7,6.6)
            for txt,x,z in ((WORDS[i][0],-2.15,up[0]),(WORDS[i][1],-2.15,up[1])): h=letters(txt,FT,.92,.10,ink,align='LEFT',bevel=.006,res=8,on=.04); h.pass_index=20+i; parts.append((h,Matrix.Translation((0,-SD/2-.05,z))@Matrix.Translation((x,0,0))@Matrix.Rotation(math.pi/2,4,'X')))
        out.append(parts)
    return out
if CFG.get('box'): # a quick look: plain boxes instead of cast stones
    _load=load
    def load(name,k=1.):
        if name not in ('mon','dom','slab','beam','ful'): return _load(name,k)
        _load('disc',1.) if not _ST else None; m=_ST['m'][name]; lo=np.array(m['lo'])*.01*k; hi=lo+np.array(m['sz'])*.01*k; c=[(x,-z,y) for y in (lo[1],hi[1]) for z in (hi[2],lo[2]) for x in (lo[0],hi[0])]; V=np.array(c,f32)
        if name=='ful': V[4:,0]*=.25
        F=np.array([(0,1,3,2),(4,6,7,5),(0,4,5,1),(1,5,7,3),(3,7,6,2),(2,6,4,0)]); F=np.concatenate([F[:,[0,1,2]],F[:,[0,2,3]]]).astype(np.int32); return V,F
# the place of the cradle, seen from farther and higher
CX_=4.9
def gates_p(ink):
    V,F=load('gate',1.); mm_=[concrete('gate%d'%k,*c,71.+k*2.1,k=1.5,tide=.9,board=.36,cloud=.45,wear=.8,bk=.45) for k,c in enumerate(((PALE['base'],PALE['pale'],PALE['dark']),('#b9892c','#d8b468','#80591c'),(PALE['base'],PALE['pale'],PALE['dark']),('#8fb4e4','#c8daf0','#5a80b6'),(PALE['base'],PALE['pale'],PALE['dark']),('#d9621f','#ee9c62','#8f3a10')))]
    for i in range(GN): o=obj('gate%d'%i,mesh('gate%d'%i,V,F),mm_[i%6],(BO[0]+GX,GY+i*GS,7.52)); o.pass_index=3; q=letters(NAMES[i],AS+'culture-500.otf',min(1.75,13.2/len(NAMES[i])),.12,ink,align='CENTER',bevel=.006,res=10,on=.07); q.location=(BO[0]+GX,GY+i*GS-.82,5.72); q.pass_index=3
    E=1.02; ink=concrete('sgn','#2a2825','#57534c','#141312',5.,k=.5,wear=.35,pores=.5,rough=.7) # against the light it stays dark
    for t,l in (('Running on systems',1),('you already trust',0)): q=letters(t,AS+'culture-500.otf',E,.12,ink,align='CENTER',bevel=.005,res=10); q.location=(BO[0]+GX,GY-.62,7.52+.30+E*.98*l); q.rotation_euler=(math.pi/2,0,0); q.pass_index=3
    r=rods([(-3.9,3.9,[.30+E*h for h in (.10,.42,1.08,1.40)],.30+E*1.62)],r=.024); r.location=(BO[0]+GX,GY-.62,7.52)
def bowl_set_p(ink):
    out={}; x0,y0=BO; V,F=load('cradle',1.); o=obj('cradle',mesh('cradle',V,F),concrete('terra','#d9621f','#ee9c62','#8f3a10',31.,k=1.2,tide=1.1,board=.33,cloud=.36,wear=.8,bk=.55),(x0+CX_,y0+27.,10.14)); o.pass_index=3; out['c']=(x0+CX_,y0+27.,10.14)
    V,F=load('disc',2.); d=obj('disc',mesh('disc',V,F),concrete('blue','#8fb4e4','#c8daf0','#5a80b6',3.,k=1.,wear=.95,board=.24,cloud=.40,bk=.7)); d.pass_index=11; out['disc']=d
    n=block('wallN',x0+CX_,7.1,4.05,41.,y=6.,t=.9); n.data.materials[0]=concrete('wallN2',*PC,41.,k=1.5,tide=.26,board=.36,cloud=.5,wear=.8,bk=.42); h=letters('We negotiate',AS+'culture-500.otf',.90,.10,ink,bevel=.006,res=10,on=.05); h.location=(x0+CX_-3.2,6.-.50,3.06); h.pass_index=3; out['low']=(n,h)
    M1=load('dom',1.); cc=[concrete('col%d'%k,PALE['base'],PALE['pale'],PALE['dark'],51.+k*2.3,k=1.6,tide=.9,board=.36,cloud=.5,wear=.8,bk=.4) for k in range(3)]; lo=concrete('colo','#d9561a','#ee9c62','#8f3a10',61.,k=1.5,tide=.9,board=.36,cloud=.42,wear=.8,bk=.5)
    for i,hh in enumerate(COLS):
        V,F=M1; V=V.copy(); V[:,0]*=1.75/5.2; V[:,1]*=1.6; V[:,2]*=12.4/9.5; x,y=cols_at(i); o=obj('colm%d'%i,mesh('colm%d'%i,V,F),lo if i==8 else cc[i%3],(x,y,hh),(0,0,0)); o.pass_index=3
    o=block('turn',0.,10.4,7.3,41.,y=0.,sink=.05,t=1.0); o.pass_index=40; H_=[]; 
    for t in ('We forecast','You steer'): h=letters(t,AS+'culture-500.otf',1.5,.13,ink,bevel=.006,res=10,on=.07); h.pass_index=40; H_.append(h)
    out['turn']=(o,H_); turn_p(out,0.,90.); gates_p(ink); return out
TY=51.6
def turn_p(S,a,lie=0.): # one stone with two faces: a turns it round its own axis, lie lays it on its back
    o,H_=S['turn']; T=Matrix.Translation((BO[0]+6.4,BO[1]+TY,-.72+.72*float(ss(0,40,90-lie)) if lie else 0.))@Matrix.Rotation(math.radians(-lie),4,'X')@Matrix.Rotation(math.radians(a),4,'Z'); o.matrix_world=T@Matrix.Translation((0,0,7.3)); H_[0].matrix_world=T@Matrix.Translation((-4.65,-.57,5.62))@Matrix.Rotation(math.pi/2,4,'X'); H_[1].matrix_world=T@Matrix.Rotation(math.pi,4,'Z')@Matrix.Translation((-4.65,-.57,5.62))@Matrix.Rotation(math.pi/2,4,'X')
def bowl_ground_p(coarse=None,field=False):
    g_=ground
    def gr(**k): k.update(cx=BO[0]+CX_,eye=6.4,y0=2.2,spread=.95); k["cols"]=int(k.get("cols",900)*1.35); return g_(**k)
    globals()['ground']=gr
    try: bowl_ground(coarse,field)
    finally: globals()['ground']=g_
if 'BO' in globals(): BC=(BO[0]+CX_,-8.2,6.4)

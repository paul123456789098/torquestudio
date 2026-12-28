# the second place: an avenue of standing stones that ends at a slab with a screen in it, more slabs behind it
PALE=dict(name='stele',base='#b7ada0',pale='#d9d1c4',dark='#857b6e')
AVE=[(58.5,30.8,-68.),(66.5,16.8,-112.),(75.,31.1,-68.),(83.5,16.5,-112.),(92.,31.6,-70.)]
SX0=113.; SGAP=5.2; SN=12; SW,SH,SD=10.6,6.35,1.1; DW,DH=5.2,9.5 # the first carries the screen, the others are taller and narrower, the last has a window in it
SX=[SX0+i*SGAP for i in range(SN-1)]+[SX0+(SN-2)*SGAP+8.4]; WIN=7.25 # the middle of the window above the foot
def avenue(ink):
    V,F=load('mon',1.); mk=json.load(open(AS+'marks.json')); wd=[4.3,3.3,2.9,3.6,2.9]
    for i,(x,y,a) in enumerate(AVE):
        m=concrete('mon%d'%i,PALE['base'],PALE['pale'],PALE['dark'],11.+i,k=1.6,tide=1.15,board=.31,cloud=.5,wear=.8,bk=.45); o=obj('mon%d'%i,mesh('mon%d'%i,V*np.array([1.,1.,1.+.06*((i*7)%3-1)]),F),m); B=base(x,y,-.12,a); o.matrix_world=B@Matrix.Translation((0,0,9.2*(1.+.06*((i*7)%3-1))))@Matrix.Rotation(math.radians([1.1,-.8,.6,-1.2,.9][i]),4,'Y'); o.pass_index=3
        s=mark(mk[i],wd[i],.09,ink); hang(s,B,0,4.6,.85+.045); s.pass_index=3
def sign(ink): # the wheel goes under a beam with a sign on it
    x=49.5; V,F=load('beam',2.); b=obj('signbeam',mesh('signbeam',V*np.array([.80,.8,.9]),F),paint('orange2','#d9561a',6.)); b.matrix_world=base(x,24.,6.6,-90.); b.pass_index=3
    V,F=load('dom',1.)
    for i,y in enumerate((14.6,33.4)): V2=V.copy(); V2[:,0]*=1.15/5.2; V2[:,1]*=1.15/1.1; m=concrete('leg%d'%i,'#b9892c','#d8b468','#80591c',15.+i,k=1.4,tide=1.,board=.33,cloud=.42,bk=.6); o=obj('leg%d'%i,mesh('leg%d'%i,V2,F),m); o.matrix_world=base(x,y,5.81,-90.); o.pass_index=3
    E_=1.16; B=base(x-.42,24.,6.6,-90.); FT=AS+'culture-500.otf' # the wheel rolls through between the words
    for t,xx,al in (('Backed by the',-2.35,'RIGHT'),('world\u2019s best',2.35,'LEFT')): q=letters(t,FT,E_,.10,ink,align=al,bevel=.006,res=10); q.matrix_world=B@Matrix.Translation((xx,0,.33))@Matrix.Rotation(math.pi/2,4,'X'); q.pass_index=3
    r=rods([(-9.75,-2.5,[.33+E_*.10,.33+E_*.42],.33+E_*.62),(2.5,9.0,[.33+E_*.10,.33+E_*.42],.33+E_*.62)]); r.matrix_world=B
def wall_auto(ink): # what they do, said once, beside the falling stones
    V,F=load('slab',1.); V=V.copy(); V[:,0]*=8.2/10.6; m=concrete('wallA',PALE['base'],PALE['pale'],PALE['dark'],47.,k=1.5,tide=.8,board=.36,cloud=.5,wear=.8,bk=.4); B=base(151.,16.6,0.,-90.); o=obj('wallA',mesh('wallA',V,F),m); o.matrix_world=B@Matrix.Translation((0,0,6.3)); o.pass_index=3
    h=letters('We automate',AS+'culture-500.otf',1.22,.12,ink,bevel=.006,res=10); h.matrix_world=B@Matrix.Translation((-3.6,-.62,4.75))@Matrix.Rotation(math.pi/2,4,'X'); h.pass_index=3
WORDS=[None,('INV-014','Matched'),('INV-015','Matched'),('INV-016','Approved'),('INV-017','Cleared'),('INV-018','Matched'),('INV-019','Mismatch'),('INV-020','Approved'),('INV-021','Matched'),('INV-022','Cleared'),('INV-023','Matched'),('INV-024','Approved'),('INV-025','Matched')]
TINT={3:('#d9621f','#ee9c62','#8f3a10'),7:('#8fb4e4','#c8daf0','#5a80b6'),10:('#b9892c','#d8b468','#80591c')}
def screen_mat():
    M=Mt('screen'); im=bpy.data.images.load(AS+'ui_blank.jpg'); t=M.n('ShaderNodeTexImage',image=im); M.l(M.n('ShaderNodeTexCoord').outputs['UV'],t.inputs[0]); e=M.n('ShaderNodeEmission'); M.l(t.outputs[0],e.inputs[0]); e.inputs[1].default_value=3.2; g=M.n('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value=.18; g.inputs[0].default_value=(.05,.05,.05,1); a=M.n('ShaderNodeAddShader'); M.l(e.outputs[0],a.inputs[0]); M.l(g.outputs[0],a.inputs[1]); M.l(a.outputs[0],M.o.inputs[0]); return M.m
def slabs(ink): # pivot on the far lower edge of each
    V0,F0=load('slab',1.); V1,F1=load('dom',1.); V2,F2=load('keat',1.); out=[]; FT=AS+'culture-500.otf'
    for i in range(SN):
        V,F=(V0,F0) if i==0 else (V2,F2) if i==SN-1 else (V1*np.array([1.,1.,1.])*(1 if i%2 else np.array([-1.,-1.,1.])),F1); hh=SH if i==0 else DH
        t=TINT.get(i) or (PALE['base'],PALE['pale'],PALE['dark']); m=concrete('slab%d'%i,t[0],t[1],t[2],21.+i*1.7,k=1.5,tide=.7 if i==0 else None,board=.36,cloud=.5,wear=.8,bk=.45); o=obj('slab%d'%i,mesh('slab%d'%i,V,F),m); o.pass_index=20+i; parts=[(o,Matrix.Translation((0,0,hh)))]
        if i==0:
            me=mesh('scr',[(-5.,0,0),(5.,0,0),(5.,0,5.5),(-5.,0,5.5)],[(0,1,2,3)],smooth=False); u=me.uv_layers.new(name='UV'); u.data.foreach_set('uv',np.array([0,0,1,0,1,1,0,1],f32)); q=obj('screen',me,screen_mat()); q.pass_index=20; parts.append((q,Matrix.Translation((0,-SD/2-.012,.42))))
            h=letters('One platform for your entire financial operations.',FT,.452,.07,ink,align='CENTER',bevel=.004,res=8); h.pass_index=20; parts.append((h,Matrix.Translation((0,-SD/2+.12,SH+.13))@Matrix.Rotation(math.pi/2,4,'X')))
        else:
            up=(4.3,3.2) if i==SN-1 else (6.7,5.62) if i==1 else (7.7,6.6)
            for txt,x,al,z,E in ((WORDS[i][0],-2.15,'LEFT',up[0],.92),(WORDS[i][1],-2.15,'LEFT',up[1],.92)): h=letters(txt,FT,E,.10,ink,align=al,bevel=.006); h.pass_index=20+i; parts.append((h,Matrix.Translation((0,-SD/2-.05,z))@Matrix.Translation((x,0,0))@Matrix.Rotation(math.pi/2,4,'X')))
        out.append(parts)
    return out
def lean(parts,i,a): # a: angle of the fall away from the first camera, radians
    B=base(SX[i],24.,0.,-90.); piv=Matrix.Translation((0,SD/2,0)); M=B@piv@Matrix.Rotation(-a,4,'X')@piv.inverted()
    for o,L in parts: o.matrix_world=M@L
def fall_angles(v): # v: how far the wave has got, in slabs. Each one leans until it touches the next and then pushes it
    hh=lambda i: SH if i==0 else DH; a=np.zeros(SN); m=min(SN-1,int(v))
    for i in range(SN-1,-1,-1):
        if i>m: a[i]=0
        elif i==m: a[i]=(v-m)*math.asin((SX[i+1]-SX[i]-SD)/hh(i)) if m<SN-1 else (v-m)*(math.pi/2)
        else: a[i]=max(0.,a[i+1]+math.asin(max(-1,min(1,((SX[i+1]-SX[i])*math.cos(a[i+1])-SD)/hh(i)))))
    return np.minimum(a,math.pi/2)

# ---------------------------------------------------------------- the third place: a cradle in still water, a wall that carries the words, a field of columns behind
BO=(600.,0.) # where it is on the coast
RC,RD=8.6,2.6 # the cradle and the disc in it
BAR=250.
def land2(x,y): # the same beach with a sandbar behind the still water
    h=land(x,y); q=fbm(x/23.+9.1,y/8.+4.,61,4)*.10+fbm(x/4.8,y/2.9,63,3)*.030; r=ripple(x+.4*noise(x/2.6,y/2.6,67),y+.25*noise(x/1.9,y/1.9,69)); bar=.030+q*1.05+(r-.45)*.026*ss(-.3,.3,fbm(x/5,y/3.6,71,2))*ss(-.02,.03,q+.03); on=ss(50,58,y+3.*noise(x/14.,y/14.,73))*ss(BAR+18.,BAR,y); low=ss(15.,21.,y)*ss(54.,48.,y); return (h*(1-low)+(np.minimum(h,-.02)-.03)*low)*(1-on)+bar*on
COLS=[5.2,6.6,8.3,7.2,9.6,11.0,9.0,6.1,3.4,4.6,6.9,9.2,11.6] # what is in the account, week after week
def cols_at(i): return BO[0]+6.4+(i-6)*4.15,86.+4.2*math.sin((i-6)*.42)
GX,GY,GS,GN=14.7,122.,11.,10 # the gates stand one behind another
NAMES=['SAP','Oracle','Workday','Sage','DATEV','Xero','Stripe','Slack','Gmail','Salesforce']
def gates(ink):
    V,F=load('gate',1.); mm_=[concrete('gate%d'%k,*c,71.+k*2.1,k=1.5,tide=.9,board=.36,cloud=.45,wear=.8,bk=.45) for k,c in enumerate(((PALE['base'],PALE['pale'],PALE['dark']),('#b9892c','#d8b468','#80591c'),(PALE['base'],PALE['pale'],PALE['dark']),('#8fb4e4','#c8daf0','#5a80b6'),(PALE['base'],PALE['pale'],PALE['dark']),('#d9621f','#ee9c62','#8f3a10')))]
    for i in range(GN): o=obj('gate%d'%i,mesh('gate%d'%i,V,F),mm_[i%6],(BO[0]+GX,GY+i*GS,7.52)); o.pass_index=3; q=letters(NAMES[i],AS+'culture-500.otf',min(1.75,13.2/len(NAMES[i])),.12,ink,align='CENTER',bevel=.006,res=10); q.location=(BO[0]+GX,GY+i*GS-.82,5.72); q.pass_index=3
    V,F=load('slab',1.); m=concrete('wallG',PALE['base'],PALE['pale'],PALE['dark'],83.,k=1.5,tide=.8,board=.36,cloud=.5,wear=.8,bk=.4); o=obj('wallG',mesh('wallG',V,F),m,(BO[0]+GX-10.6,GY-1.2,6.25)); o.pass_index=3
    for t,z in (('Running on systems',4.82),('you already trust',3.72)): q=letters(t,AS+'culture-500.otf',1.06,.12,ink,bevel=.005,res=10); q.location=(BO[0]+GX-10.6-4.75,GY-1.2-.62,z); q.pass_index=3
def lights(k): # at dusk every word on a stone begins to glow
    for m in bpy.data.materials:
        if m.name.startswith('ink'):
            for n in m.node_tree.nodes:
                if n.type=='BSDF_PRINCIPLED': n.inputs['Emission Color'].default_value=(1.,.78,.50,1.); n.inputs['Emission Strength'].default_value=k
def bowl_set(ink):
    out={}; x0,y0=BO; V,F=load('cradle',1.); o=obj('cradle',mesh('cradle',V,F),concrete('terra','#d9621f','#ee9c62','#8f3a10',31.,k=1.2,tide=1.1,board=.33,cloud=.36,wear=.8,bk=.55),(x0+4.9,y0+27.,10.14)); o.pass_index=3; out['c']=(x0+4.9,y0+27.,10.14)
    V,F=load('disc',2.); d=obj('disc',mesh('disc',V,F),concrete('blue','#8fb4e4','#c8daf0','#5a80b6',3.,k=1.,wear=.95,board=.24,cloud=.40,bk=.7)); d.pass_index=11; out['disc']=d
    V,F=load('slab',1.); W_=concrete('wall',PALE['base'],PALE['pale'],PALE['dark'],41.,k=1.5,tide=.8,board=.36,cloud=.5,wear=.8,bk=.4); V=V.copy(); V[:,0]*=11./10.6; V[V[:,2]>-3.2,2]+=2.1; w=obj('wall',mesh('wall',V,F),W_,(x0-10.85,y0+29.,6.1),(0,0,0)); w.pass_index=3; out['wall']=[x0-10.85-5.5,y0+29.-.56,8.2,11.,8.45]
    h=letters('We negotiate',AS+'culture-500.otf',1.36,.12,ink,bevel=.006,res=10); h.location=(x0-10.85-4.85,y0+29.-.62,6.55); h.pass_index=3
    M1=load('dom',1.); cc=[concrete('col%d'%k,PALE['base'],PALE['pale'],PALE['dark'],51.+k*2.3,k=1.6,tide=.9,board=.36,cloud=.5,wear=.8,bk=.4) for k in range(3)]; lo=concrete('colo','#d9561a','#ee9c62','#8f3a10',61.,k=1.5,tide=.9,board=.36,cloud=.42,wear=.8,bk=.5)
    for i,hh in enumerate(COLS):
        V,F=M1; V=V.copy(); V[:,0]*=1.75/5.2; V[:,1]*=1.6; V[:,2]*=12.4/9.5; x,y=cols_at(i); o=obj('colm%d'%i,mesh('colm%d'%i,V,F),lo if i==8 else cc[i%3],(x,y,hh),(0,0,0)); o.pass_index=3
    out['pages']=[]
    for i,(t,x) in enumerate((('We forecast',x0-6.4),('You steer',x0+19.4))): # two slabs that lie on the sand until they are needed
        V,F=load('slab',1.); V=V.copy(); V[:,0]*=9.8/10.6; o=obj('wallf%d'%i,mesh('wallf%d'%i,V,F),W_); o.pass_index=40+i; h=letters(t,AS+'culture-500.otf',1.5,.13,ink,bevel=.006,res=10); h.pass_index=40+i
        out['pages'].append((x,o,h))
    turn_pages(out,90.)
    gates(ink); return out
def turn_pages(S,a): # degrees: 90 lies on its back, 0 stands
    for x,o,h in S['pages']: T=Matrix.Translation((x,BO[1]+66.,-.72+.92*float(ss(0,40,a))))@Matrix.Rotation(math.radians(-a),4,'X'); o.matrix_world=T@Matrix.Translation((0,0,6.35)); h.matrix_world=T@Matrix.Translation((-4.3,-.62,4.62))@Matrix.Rotation(math.pi/2,4,'X')
def swing(S,phi): # phi: where the disc is in the cradle, radians to the right of its lowest point
    x,y,z=S['c']; R=RC-RD; S['disc'].location=(x+R*math.sin(phi),y,z-R*math.cos(phi)); S['disc'].rotation_euler=(0,phi*(RC/RD-1.),0)
def bowl_ground(coarse=None,field=False):
    x0,y0=BO; ground(rows=900 if coarse else int(H*1.3),cols=700 if coarse else int(W*1.05),y1=50. if field else 175.,spread=.80,eye=1.6,cx=x0,fn=land2,extra=prints([(x0-1.6,1.4),(x0-2.4,5.),(x0-3.6,9.5),(x0-3.2,14.)])).pass_index=1
    g=obj('sand2',mesh('sand2',np.stack([a.ravel() for a in (lambda X,Y:(X,Y,land2(X,Y)-.05))(*np.meshgrid(np.linspace(x0-900,x0+900,700),np.linspace(-300,420,300)))],1),grid=(300,700)),bpy.data.materials['sand']); g.pass_index=1
    if field:
        s=.16 if coarse else .06; X,Y=np.meshgrid(np.arange(x0-40,x0+54,s),np.arange(50.,132.,s)); o=obj('sand3',mesh('sand3',np.stack([X,Y,land2(X,Y)],-1).reshape(-1,3),grid=X.shape),bpy.data.materials['sand']); o.pass_index=1
        X,Y=np.meshgrid(np.arange(x0-130,x0+150,.3),np.arange(48.,262.,.3)); o=obj('sand4',mesh('sand4',np.stack([X,Y,land2(X,Y)-.012-.05*((X>x0-39)&(X<x0+53)&(Y>51)&(Y<131))],-1).reshape(-1,3),grid=X.shape),bpy.data.materials['sand']); o.pass_index=1
    water(); surf((275.,300.,330.)); debris(); headland(-1); headland(1,1500.,9)
    for o in list(bpy.data.objects):
        if o.name.startswith(('debris','surf','head')): o.location.x+=x0
    far_figures(); [setattr(o.location,'x',o.location.x+x0) for o in bpy.data.objects if o.name.startswith('f_')]; people([('manA',x0-19.5,40.,-.05,160.),('manC',x0+25.,58.,-.03,-120.)]); gull([(x0+a,b,c,d) for a,b,c,d in ((-2.5,60,20.5,1.),(1.2,64,21.8,.95),(-6.,72,23.,.9))])

# the day goes round: where the sun is, how strong, what colour
def sunat(s): # s 0..1
    az=float(np.interp(s,[0,.3,.6,.85,1.],[-122.,-78.,-28.,4.,15.])); el=float(np.interp(s,[0,.25,.5,.72,.88,1.],[15.,17.,17.,12.,6.2,2.1])); k=float(ss(1.,17.,el)); return az,el,[1.,.42+.34*k,.13+.37*k],3.2+7.8*k
def setsun(s):
    az,el,c,e=sunat(s); w=bpy.context.scene.world; t=[n for n in w.node_tree.nodes if n.type=='TEX_SKY'][0]; t.sun_elevation=math.radians(el); t.sun_rotation=math.radians(az); o=bpy.data.objects['sun']; o.data.energy=e; o.data.color=c; o.rotation_euler=sundir(el,az).to_track_quat('Z','Y').to_euler()
    for n in w.node_tree.nodes:
        if n.type=='MAPPING': n.inputs[1].default_value=(s*1.6,s*.5,0) # clouds run while the day goes
    lights(2.6*float(ss(.44,.74,s))); return dict(sun=[el,az],ev=float(-1.05+.30*ss(12.,3.,el)),sun_disc=float(ss(9.,4.,el)))
PC=(PALE['base'],PALE['pale'],PALE['dark'])
def block(name,x,w_,h_,seed,col=PC,y=25.,t=1.1,sink=.15): # a cast slab of any size: the corners keep their shape
    V,F=load('slab',1.); V=V.copy(); a=5.3-.6; xa=np.abs(V[:,0]); V[:,0]=np.sign(V[:,0])*np.where(xa<=a,xa*(w_/2-.6)/a,w_/2-(5.3-xa)); V[:,1]*=t/1.1; H_=h_+sink; zt=-V[:,2]; V[:,2]=-np.where(zt<.6,zt,np.where(zt>5.75,H_-(6.35-zt),.6+(zt-.6)*(H_-1.2)/5.15)); m=concrete(name,*col,seed,k=1.5,tide=.6,board=.36,cloud=.5,wear=.8,bk=.42); o=obj(name,mesh(name,V,F),m,(x,y,h_)); o.pass_index=3; return o

# shot 7. Three numbers cut in the beach and the tide that comes for them
exec(compile(open(os.path.expanduser('~/claude-blend/assets/re_causa/film/lib.py')).read(),'lib','exec')) if 'Mt' not in globals() else None
exec(compile(open(AS+'world.py').read().replace('from lib import *',''),'world','exec')); exec(compile(open(AS+'journey.py').read(),'journey','exec')); exec(compile(open(AS+'pj.py').read(),'pj','exec'))
SPP,GPU,FR=CFG.get('spp',36),CFG.get('gpu',True),CFG.get('frames',list(range(49)))
sc=reset(GPU,SPP,CFG.get('thr',.026)); sky(SUN['el'],SUN['az'],cseed=3.1); X=BO[0]+GX; BAR=400.
G=np.load(AS+'digits.npz'); DG=G['d'].astype(f32)/255.; gx0,gx1,gy0,gy1=[float(v) for v in G['r']] # how deep, 0..1, over a rectangle of sand
for a_,b_,s_h in ((236.,243.7,1.8),(243.7,253.1,3.2),(253.1,268.,5.5)): r0,r1=int((gy1-b_)/(gy1-gy0)*(DG.shape[0]-1)),int((gy1-a_)/(gy1-gy0)*(DG.shape[0]-1)); DG[r0:r1]=np.roll(DG[r0:r1],int(round(s_h/(gx1-gx0)*(DG.shape[1]-1))),1) # one straight edge for a tall picture
def shore(x,y): # flat wet sand that slopes a little to the sea, ripples only here and there
    q=fbm(x/26.+2.,y/11.+7.,81,4)*.030+fbm(x/6.,y/3.4,83,3)*.010; r=ripple(x+.4*noise(x/2.6,y/2.6,67),y+.25*noise(x/1.9,y/1.9,69)); return .115-.0021*(y-236.)+q+(r-.45)*.012*ss(-.1,.35,fbm(x/7.,y/4.6,85,2))+noise(x*9.,y*9.,91)*.0011
def dug(x,y,z):
    m=(x>gx0)&(x<gx1)&(y>gy0)&(y<gy1)
    if m.any(): u=(x[m]-gx0)/(gx1-gx0)*(DG.shape[1]-1); v=(gy1-y[m])/(gy1-gy0)*(DG.shape[0]-1); i=np.clip(u.astype(int),0,DG.shape[1]-2); j=np.clip(v.astype(int),0,DG.shape[0]-2); a,b=u-i,v-j; f=(DG[j,i]*(1-a)+DG[j,i+1]*a)*(1-b)+(DG[j+1,i]*(1-a)+DG[j+1,i+1]*a)*b; n=noise(x[m]*4.,y[m]*4.,93); z[m]+=-.24*ss(.42,.80,f+.05*n)+.075*np.exp(-((f-.24)/.12)**2)*(1+.7*n)+.02*ss(.8,1.,f)*noise(x[m]*11,y[m]*11,95)
    return z
c_=CFG.get('coarse'); s_=.10 if c_ else .034; X_,Y_=np.meshgrid(np.arange(X-23,X+19,s_),np.arange(214.,275.,s_)); Z_=dug(X_,Y_,shore(X_,Y_)); sand(); o=obj('sand5',mesh('sand5',np.stack([X_,Y_,Z_],-1).reshape(-1,3),grid=X_.shape),bpy.data.materials['sand']); o.pass_index=1
X_,Y_=np.meshgrid(np.arange(X-420,X+420,1.2),np.arange(150.,340.,.6)); inn=(X_>X-20.6)&(X_<X+16.6)&(Y_>216.)&(Y_<272.6); o=obj('sand6',mesh('sand6',np.stack([X_,Y_,shore(X_,Y_)-.5*inn],-1).reshape(-1,3),grid=X_.shape),bpy.data.materials['sand']); o.pass_index=1
wt=water(); wt.location.z=-.02; surf((330.,356.,390.)); [setattr(o.location,'x',o.location.x+X) for o in bpy.data.objects if o.name.startswith('surf')]; headland(-1); headland(1,1500.,9)
for o in bpy.data.objects:
    if o.name.startswith('head'): o.location.x+=BO[0]
people([('manA',X+15.,262.,.06,-150.),('dog',X+13.4,261.2,.06,-60.)]); log('place')
def m_tide():
    M=Mt('tide'); P=M.pos(); d=M.attr('d'); n1=M.noise(P,1.7,6,.62,.5); n2=M.noise(P,7.,5,.65); wa=M.n('ShaderNodeTexNoise'); wa.inputs['Scale'].default_value=1.3; wa.inputs['Detail'].default_value=5; wa.inputs['Roughness'].default_value=.62; M.l(P,wa.inputs['Vector']); wv=M.n('ShaderNodeVectorMath',operation='MULTIPLY_ADD'); M.l(wa.outputs[1],wv.inputs[0]); wv.inputs[1].default_value=(1.5,1.3,0); M.l(P,wv.inputs[2]); PW=wv.outputs[0]; v1=M.vor(PW,2.9,'DISTANCE_TO_EDGE'); v2=M.vor(M.scale(PW,(1.,1.,1.),(3,5,1)),7.4,'DISTANCE_TO_EDGE'); v3=M.vor(M.scale(PW,(1.,1.,1.),(8,2,1)),17.,'DISTANCE_TO_EDGE'); w=M.mul(M.math('SUBTRACT',n2,.5),.5)
    lace=M.math('MAXIMUM',M.mul(M.ramp(M.add(v1,M.mul(w,.35)),.15,.01),.85),M.math('MAXIMUM',M.mul(M.ramp(M.add(v2,M.mul(w,.30)),.12,.01),.7),M.mul(M.ramp(M.add(v3,M.mul(w,.25)),.14,.02),.5))); age=M.mul(M.ramp(d,5.2,.5),M.ramp(n1,.36,.58)); lip=M.ramp(M.add(d,M.mul(M.math('SUBTRACT',n2,.5),.35)),.46,.08); foam=M.math('MAXIMUM',M.mul(lace,age),lip,clamp=True); foam=M.mul(foam,M.ramp(M.add(n2,M.mul(lip,.5)),.30,.52))
    nb=M.bump(M.noise(P,3.2,4,.55),.030,.35); nb=M.bump(M.noise(M.scale(P,(1,2.2,1)),.9,3),.10,.25,nb); nf=M.bump(M.add(n2,foam),.03,.9,nb)
    fr=M.n('ShaderNodeFresnel'); fr.inputs[0].default_value=1.333; M.l(nb,fr.inputs['Normal']); tr=M.n('ShaderNodeBsdfTransparent'); tr.inputs[0].default_value=(.86,.90,.89,1); g=M.n('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value=.03; M.l(nb,g.inputs['Normal']); a=M.n('ShaderNodeMixShader'); M.l(fr.outputs[0],a.inputs[0]); M.l(tr.outputs[0],a.inputs[1]); M.l(g.outputs[0],a.inputs[2])
    df=M.n('ShaderNodeBsdfDiffuse'); df.inputs[0].default_value=(.86,.87,.86,1); M.l(nf,df.inputs['Normal']); tl=M.n('ShaderNodeBsdfTranslucent'); tl.inputs[0].default_value=(.8,.8,.8,1); f2=M.n('ShaderNodeMixShader'); f2.inputs[0].default_value=.3; M.l(df.outputs[0],f2.inputs[1]); M.l(tl.outputs[0],f2.inputs[2]); b=M.n('ShaderNodeMixShader'); M.put(b.inputs[0],foam); M.l(a.outputs[0],b.inputs[1]); M.l(f2.outputs[0],b.inputs[2]); M.l(b.outputs[0],M.o.inputs[0]); return M.m
TM=m_tide(); tide=None; s2=.16 if c_ else .05
def front(x,Y0): return Y0+1.5*noise(x/9.,x*0+Y0*.045,97)+.55*noise(x/2.9,x*0+Y0*.09,98)+.12*noise(x/.7,x*0+Y0*.2,99)
def flood(Y0):
    global tide
    if tide: me=tide.data; bpy.data.objects.remove(tide); bpy.data.meshes.remove(me)
    x=np.concatenate([X-32-np.cumsum(np.linspace(.2,9.,46))[::-1],np.arange(X-32,X+32,s2),X+32+np.cumsum(np.linspace(.2,9.,46))]); r=np.concatenate([np.linspace(0,1.,26)**1.6*1.2,np.arange(1.25,20.,s2*2.2),np.linspace(20.,95.,120)]); XX,RR=np.meshgrid(x,r); YY=front(XX,Y0)+RR; base=.115-.0021*(YY-236.)+.022; th=.030*(1-np.exp(-RR/.07))+.012*np.minimum(RR,9.)*.35+.02*np.exp(-((RR-1.4)/.8)**2); ZZ=np.maximum(base+th-.004-.03*np.exp(-RR/.02),-.018+.0*RR); tide=obj('tide',mesh('tide',np.stack([XX,YY,ZZ],-1).reshape(-1,3),grid=XX.shape,attrs={'d':RR.reshape(-1)}),TM); tide.pass_index=2
cam=pcam((X,227,3.25),focus=27.,fstop=5.6); log('scene')
def cr(P,k):
    P=np.array(P,float); x=P[:,0]; m=np.gradient(P[:,1:],x,axis=0); i=int(np.clip(np.searchsorted(x,k)-1,0,len(x)-2)); h=x[i+1]-x[i]; t=(k-x[i])/h; t2,t3=t*t,t*t*t; return (2*t3-3*t2+1)*P[i,1:]+(t3-2*t2+t)*h*m[i]+(-2*t3+3*t2)*P[i+1,1:]+(t3-t2)*h*m[i+1]
KEY=[(-1,X,227.,3.25,X,277.,3.25),(2,X,226.2,5.4,X,268.,3.0),(5,X+.3,222.4,11.0,X+.3,256.,1.4),(8,X+.5,219.4,16.4,X+.5,250.,.2),(10,X+.5,218.6,18.,X+.5,249.4,0.),(11,X+.5,218.6,18.,X+.5,249.4,0.)]
DAY=NIGHT=None
def pose(k):
    global DAY,NIGHT
    if DAY is None: # both skies in one: the evening comes in where the day goes out
        DAY=bpy.context.scene.world; nt=DAY.node_tree; b0=[q for q in nt.nodes if q.type=='BACKGROUND'][0]; had=set(nt.nodes); b1=dusk_sky(into=DAY); mp=[q for q in nt.nodes if q.type=='MAPPING' and q not in had]; ms=nt.nodes.new('ShaderNodeMixShader'); nt.links.new(b0.outputs[0],ms.inputs[1]); nt.links.new(b1.outputs[0],ms.inputs[2]); nt.links.new(ms.outputs[0],[q for q in nt.nodes if q.type=='OUTPUT_WORLD'][0].inputs[0]); NIGHT=(ms,mp)
    sl=bpy.data.objects['sun']; sl.hide_render=k>=45
    q=min(k,10); v=cr(KEY,q); lo=Vector(v[:3]); lk=Vector(v[3:6]); d=lk-lo; pt=math.atan2(d.z,math.hypot(d.x,d.y)); yw=-math.atan2(d.x,d.y); dn=float(ss(35.2,48.3,k)) # the camera comes down to the water while the sun goes into it
    if dn>0: lo=Vector((lo.x,lo.y+5.*dn,lo.z*(.75/lo.z)**dn)); pt+=(math.radians(-27.)-pt)*dn
    cam.location=lo; cam.rotation_euler=(math.pi/2+pt,0,yw); cam.data.shift_y=(.655-.5)*H/W*(1-float(ss(-.5,9.,k))); cam.data.dof.focus_distance=float(np.interp(q,[0,5,9],[40,22,21])); cam.data.dof.aperture_fstop=float(np.interp(q,[0,9],[4.,9.])); Y0=float(np.interp(k,[0,10,36,42,48],[279.,274.,236.625,226.,220.])); flood(Y0); tide.location.z=.055*float(ss(37,42,k))
    r=setsun(.95); r['s_']=1.; r['tide']=Y0; n=float(ss(36.,44.6,k))
    if n>0:
        el=r['sun'][0]; e=el*(1-n)-1.1*n; az=r['sun'][1]; r['sun']=[e,az]; t=[q for q in DAY.node_tree.nodes if q.type=='TEX_SKY'][0]; t.sun_elevation=math.radians(e); sl.rotation_euler=sundir(e,az).to_track_quat('Z','Y').to_euler(); lo_=float(ss(-.35,.35,e)); sl.data.energy*=lo_*(.35+.65*float(ss(0,el,e))); sl.data.color=(1.,.42-.14*n,.13-.08*n); r['sun_disc']=1.
    for o in bpy.data.objects:
        if o.name.startswith('head'): o.visible_glossy=k<40.5 # the gap between the hills would lie on the water like a sheet of paper
    m=float(ss(41.3,45.7,k)); NIGHT[0].inputs[0].default_value=m; r['ev']+=(-.35-r['ev'])*m; r['sun_disc']*=1-m
    for q in NIGHT[1]: q.inputs[1].default_value=(0,0,0)
    return r
film(CFG.get('name','pt_sand'),FR,pose,W,H,CFG.get('budget',520.))

# the numbers already lie in the beach behind the last window: the same sand, letters and water as in the next shot
def letter_ground(src):
    s=open(AS+src).read().split('\n'); f=lambda a:[i for i,l in enumerate(s) if l.startswith(a)][0]; ns=dict(globals()); ns['X']=XL=BO[0]+GX; ns['c_']=CFG.get('coarse'); code='\n'.join(s[f('G=np.load'):f('c_=CFG.get')]+s[f('def m_tide'):f('cam=')]); exec(compile(code,src,'exec'),ns); UP=.02
    for n,off in (('sand5',0.),('sand4',.012),('sand2',.05)):
        o=bpy.data.objects.get(n)
        if not o: continue
        me=o.data; co=np.empty(len(me.vertices)*3,f32); me.vertices.foreach_get('co',co); co=co.reshape(-1,3); m=co[:,1]>196.; x,y=co[m,0].astype(float),co[m,1].astype(float); w=ss(200.,212.,y); z=co[m,2]*(1-w)+(ns['shore'](x,y)+UP-off)*w; z-=.01*ss(213.,214.,y)+.6*ss(213.95,214.05,y); co[m,2]=z; me.vertices.foreach_set('co',co.ravel()); me.update()
    s_=.10 if CFG.get('coarse') else .034; X_,Y_=np.meshgrid(np.arange(XL-23,XL+19,s_),np.arange(213.,275.,s_)); Z_=ns['dug'](X_,Y_,ns['shore'](X_,Y_))+UP-.02*(1-ss(213.,213.5,Y_)); o=obj('sandL',mesh('sandL',np.stack([X_,Y_,Z_],-1).reshape(-1,3),grid=X_.shape),bpy.data.materials['sand']); o.pass_index=1
    X_,Y_=np.meshgrid(np.arange(XL-420,XL+420,1.2),np.arange(213.2,340.,.6)); inn=(X_>XL-20.6)&(X_<XL+16.6)&(Y_>214.)&(Y_<272.6); o=obj('sandM',mesh('sandM',np.stack([X_,Y_,ns['shore'](X_,Y_)+UP-.02-.5*inn],-1).reshape(-1,3),grid=X_.shape),bpy.data.materials['sand']); o.pass_index=1
    for o in list(bpy.data.objects):
        if o.name.startswith('surf'): bpy.data.objects.remove(o)
    surf((330.,356.,390.)); [setattr(o.location,'x',o.location.x+XL) for o in bpy.data.objects if o.name.startswith('surf')]; ns['tide']=None; ns['flood'](279.); ns['tide'].location.z=UP
    pl=[l for l in s if l.startswith('people(')]; exec(compile(pl[0],src,'exec'),ns) if pl else None # the man with the dog is already there
    return ns

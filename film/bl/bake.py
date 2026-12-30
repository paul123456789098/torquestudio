# the light every leaf gets, on both its sides, and the light on the wood. on the Mac through CFG, here: -- set spp
import sys,os
_H=CFG['home'] if 'CFG' in globals() else '/home/claude/og/film/bl/'
for _m in ('fl','shots','green'): sys.modules.pop(_m,None)
if _H not in sys.path: sys.path.insert(0,_H)
from shots import *
def bake(o,what,spp):
    sc=bpy.context.scene; sc.cycles.samples=spp; sc.cycles.use_denoising=False; sc.cycles.use_adaptive_sampling=False; b=sc.render.bake; b.target='VERTEX_COLORS'; b.use_pass_direct='D' in what; b.use_pass_indirect='I' in what; b.use_pass_color=False; b.use_clear=True
    me=o.data; a=me.color_attributes.get('b') or me.color_attributes.new('b','FLOAT_COLOR','POINT'); me.color_attributes.active_color=a
    for q in bpy.context.selected_objects: q.select_set(False)
    o.select_set(True); bpy.context.view_layer.objects.active=o; bpy.ops.object.bake(type='DIFFUSE'); v=np.empty(len(me.vertices)*4,np.float32); me.color_attributes['b'].data.foreach_get('color',v); return v.reshape(-1,4)[:,:3].copy()
def hide(o): o.visible_camera=o.visible_diffuse=o.visible_glossy=o.visible_transmission=o.visible_shadow=o.visible_volume_scatter=False
def run(k,spp,out):
    sc=setup(640,360,spp,.0,6,False); reset(); build(dict(hall='hall',slit='slit',well='well',court='court')[k],True,'full',{}); garden(k,False); d=np.load(GEO+'garden.npz'); res={}; w=flat('probe',(.8,.8,.8),1.,0.); P=[]
    for n in sorted({q.split('|')[1] for q in d.files if q.split('|')[0]==k}):
        L,V,F=[d['%s|%s|%s'%(k,n,a)] for a in 'LVF']; c=L[:,:3]+L[:,3:6]*L[:,9:10]*.5; D,N=L[:,3:6],L[:,6:9]; S=np.cross(D,N); r=np.maximum(L[:,9:10]*.22,.004); T=[]
        for sg in (1,-1): e=N*sg*.0025; T.append(np.stack([c+e+D*r,c+e+(-.5*D+.866*S*sg)*r,c+e+(-.5*D-.866*S*sg)*r],1))
        T=np.stack(T,1).reshape(-1,3); f=np.arange(len(T)).reshape(-1,3); me=mesh('pr',T,f,None,False); fn=np.cross(T[f[:,1]]-T[f[:,0]],T[f[:,2]]-T[f[:,0]]); want=np.repeat(N,2,0)*np.tile([1,-1],len(N))[:,None]
        if ((fn*want).sum(1)<0).mean()>.5: me=mesh('pr',T,f[:,::-1],None,False)
        o=obj('pr_'+n,me,w); hide(o); P.append((n,'E',o,len(L)))
        if len(V): 
            m2=mesh('pw',V,F,None,True); nn=np.empty(len(V)*3,np.float32); m2.vertices.foreach_get('normal',nn); nn=nn.reshape(-1,3); m3=mesh('pw3',V+nn*.004,F,None,True); o=obj('pw_'+n,m3,w); hide(o); P.append((n,'W',o,len(V))); res[n+'|N']=nn.astype(np.float16)
    if k=='hall':
        for n,t,o,m in P: res[n+'|'+t]=bake(o,'I',spp)
        for l in [x for x in bpy.data.objects if x.type=='LIGHT']: bpy.data.objects.remove(l,do_unlink=True)
        for n,t,o,m in P: res[n+'|'+t]+=bake(o,'D',spp)
    elif k=='well':   # what stands at the pool is seen at the beginning, what hangs higher later
        aim(*sunw(.08))
        for n,t,o,m in P: res[n+'|'+t]=bake(o,'DI',spp)
        aim(*sunw(.60))
        for n,t,o,m in P:
            hi=bake(o,'DI',spp); z=np.empty(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',z); q=np.clip((z.reshape(-1,3)[:,2:3]-3.)/3.,0,1); res[n+'|'+t]=res[n+'|'+t]*(1-q)+hi*q
    else:
        for n,t,o,m in P: res[n+'|'+t]=bake(o,'DI',spp)
    for n,t,o,m in P:
        q=res[n+'|'+t]; res[n+'|'+t]=(q.reshape(m,2,3,3).mean(2) if t=='E' else q).astype(np.float16); log(k,n,t,m,res[n+'|'+t].reshape(-1,3).mean(0))
    os.makedirs(out,exist_ok=True); np.savez_compressed(out+k+'.npz',**res)
if 'CFG' in globals():
    for k in CFG['left']:
        t0=time.time()
        if t0-CFG['t0']>CFG['budget']-120: break
        run(k,CFG.get('spp',64),CFG['out']); open(CFG['out']+k+'.done','w').write('%.1f'%(time.time()-t0)); print('KEY',CFG['name'],k,'%.1f s'%(time.time()-t0),flush=True)
elif __name__=='__main__': a=sys.argv[sys.argv.index('--')+1:]; run(a[0],int(a[1]),'/home/claude/og/film/bake/')

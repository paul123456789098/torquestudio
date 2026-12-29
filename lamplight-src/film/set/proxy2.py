# rough copies, faster: first the distance of every frame in one go, then the light of every frame in one go
import sys,os,json,time,traceback; sys.path.insert(0,'/home/claude/film'); os.environ['LL_TEX']='t512'
import film as FI,takes as TK,moves as MV,coins as CN,shoot; from film import *
D='/home/claude/px/'; F=FI.open_set(rain=2500,coins=True,table=True,faq=True); sc=bpy.context.scene; O=os.environ.get('ORDER','TF MT RM GR HV VC FX CG').split(); L=[(k,i) for k in O for i in range(MV.N[k])]; only=sys.argv[1:] 
def geo(o): F.E.rotation_euler=(0,0,D2R(o['turn'])); CN.show(F,F.coins,o['coins']); setcam(o['cam']); sc.camera.data.dof.use_dof=False; bpy.context.view_layer.update()
if os.environ.get('DYN','1')=='1': sc.cycles.debug_bvh_type='DYNAMIC_BVH'
if not only or 'z' in only:
    TK.merge(F,True); F.mode='m'; MV.put(F,MV.at('T','F',0)); engine(960,540,1); sc.cycles.pixel_filter_type='BOX'; sc.cycles.filter_width=.01; sc.cycles.max_bounces=0; TK.groups_only([]); H=[o for o in bpy.data.objects if o.type=='LIGHT' and not o.hide_render]
    for o in H: o.hide_render=True
    for k,i in L:
        n='zc_%s_%02d'%(k,i)
        if os.path.exists(D+n+'.ok'): continue
        t=time.time(); geo(MV.at(k[0],k[1],MV.U[k][i])); shoot.zonly(D+n); open(D+n+'.ok','w').write('1'); print(n,'%.1fs'%(time.time()-t),flush=True)
    for o in H: o.hide_render=False
    sc.cycles.pixel_filter_type='BLACKMAN_HARRIS'; sc.cycles.filter_width=1.5; sc.cycles.max_bounces=10
if not only or 'c' in only:
    F.mode=''; L=sorted(L,key=lambda q:(0 if q[1]%4==0 else 1,O.index(q[0]),q[1])) if 'c' in only else L
    for k,i in L:
        n='cl_%s_%02d'%(k,i)
        if os.path.exists(D+n+'.ok'): continue
        t=time.time(); TK.frame(F,k,i,D+n,480,270,8); open(D+n+'.ok','w').write('1'); print(n,'%.1fs'%(time.time()-t),flush=True)
print('all done')

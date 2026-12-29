# only the skin: which part of every frame is concrete and how light or dark the sheet is there. a few seconds a frame, for frames that were taken without it
import sys,json,time,os,glob; sys.path.insert(0,'/home/claude/og/film/bl')
from shots import *
a=dict(x.split('=') for x in sys.argv[sys.argv.index('--')+1:]); D='/home/claude/og/film/%s/'%a.get('in','mid'); L=json.load(open('/home/claude/og/film/todo.json')); SP=int(a.get('spp',10))
for it in L:
    if a.get('only') and it['name'] not in a['only'].split(','): continue
    o=D+it['name']+'/'; built=None
    for k in it['keys']:
        if not os.path.exists(o+k+'.done') or os.path.exists(o+k+'.t.exr'): continue
        t0=time.time(); import numpy as np; M_=np.load(o+k+'.npy'); q=json.load(open(o+k+'.json')) if os.path.exists(o+k+'.json') else dict(f=math.tan(math.radians(cams(it['shot'],float(k))[2])/2),s=0.); W=int(a.get('w',1536)) if it['name'][:6]!='hall_i' else 720; H=round(W*827/1512/2)*2; shot='bay%s'%k if 'shot' not in it else it['shot']; tag=shot if 'shot' not in it else it['shot']+it.get('kind','')
        if built!=tag:
            sc=setup(W,H,SP,.0,0,False); sc.cycles.use_adaptive_sampling=False; reset(); build(shot,True,it.get('kind','full'),dict(it)); built=tag
            for l in [x for x in bpy.data.objects if x.type=='LIGHT']: bpy.data.objects.remove(l,do_unlink=True)
            dark()
            v=bpy.context.view_layer
            for n in ('normal','diffuse_color','position','diffuse_indirect'): setattr(v,'use_pass_'+n,False)
        c=bpy.data.cameras.new('c'); ob=bpy.data.objects.new('c',c); bpy.context.scene.collection.objects.link(ob); bpy.context.scene.camera=ob; c.sensor_fit='HORIZONTAL'; c.sensor_width=36.; c.lens=18/q['f']; c.clip_start=.05; c.clip_end=3000; c.shift_y=q['s']; ob.matrix_world=Matrix(M_.tolist()); render(o+k+'.t.exr',True); bpy.data.objects.remove(ob); print('SKIN',it['name'],k,'%.1f s'%(time.time()-t0),flush=True)

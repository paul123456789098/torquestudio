# where every status lamp of the belt hall lies in the picture, frame by frame: python lampos.py -> lamps.json
import sys,os,json,numpy as np; PORT='p' in sys.argv; sys.argv=['x']; os.environ['FJOB']='1'
import up; from up import bpy,importlib; T=dict(spp=1,rx=480 if not PORT else 264,ry=262 if not PORT else 572,gpu=False,q=.25); X,Y=(1920,1050) if not PORT else (720,1560)
if PORT: m,S=up.start('ln',T); fr=lambda f:up.frame('ln',m,S,f)
else: m=importlib.import_module('ln'); S=m.start(T); fr=lambda f:m.frame(S,f)
L=[o for o in bpy.data.objects if o.type=='MESH' and o.name.startswith('Sphere')]; print('>> lamps',len(L)); out={}
for f in (list(range(20,47))+[50] if PORT else list(range(20,47))+[20.5,21.5,22.5,23.5,24.5,25.5,26.5,27.5,28.5,29.5,30.5,31.5,32.5,33.5,34.5,35.5,36.5,37.5,50]):
    fr(f); bpy.context.view_layer.update(); c=S.cam; q=c.data; P=np.array([list(r) for r in c.calc_matrix_camera(bpy.context.evaluated_depsgraph_get(),x=X,y=Y)@c.matrix_world.inverted()]); F_=q.lens/100; fo=q.dof.focus_distance; A=F_/q.dof.aperture_fstop; r=[]
    for i,o in enumerate(L):
        p=P@np.array([*o.matrix_world.translation,1.]); 
        if p[3]<.5: continue
        x,y=p[0]/p[3]*.5+.5,.5-p[1]/p[3]*.5
        if not(-.1<x<1.1 and -.1<y<1.1): continue
        z=p[3]; coc=abs(A*F_*(z-fo)/(z*(fo-F_)))/.36*.5; rad=max(o.dimensions)/2*F_/(z)/.36; e=[n for n in o.data.materials[0].node_tree.nodes if n.type=='EMISSION'][0]; r.append([i,round(float(x),4),round(float(y),4),round(float(coc),4),round(float(rad),4),round(float(e.inputs[1].default_value),2),round(float(z),2)])
    out[str(f)]=r
json.dump(out,open('/home/claude/work/film/lamps'+('_p' if PORT else '')+'.json','w')); print('>> ok')

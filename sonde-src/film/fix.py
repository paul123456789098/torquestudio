# FIX: at the bedside. The orange light goes out, the phone never rang
import sys,os; sys.path.insert(0,os.path.expanduser('~/claude-blend/assets/re_sonde/film') if os.path.isdir(os.path.expanduser('~/claude-blend')) else '/home/claude/work/film')
g_=globals(); RUN0=g_.get('RUN',1); g_['RUN']=0
from fx import *
exec(compile(open(HERE+'/trace.py').read(),'trace','exec'),g_)
if RUN0:
    P,L,B=build2(g_.get('LITE',0),0.,near=True); night(L=L,**g_.get('NIGHT',{})); group('phone',[o for o in D.objects if o.name.startswith('screen')]); al=hall.alarm(P,(60000,-9000),g_.get('AL',42.)); group('alarm',[l for _,l in al]); racks.WAVE['k'].outputs[0].default_value=g_.get('GLOW',7.); racks.WAVE['a'].outputs[0].default_value=-1e6
    A=dict(x=1575,y=13095,z=700,mm=42,f=3.2,shift=(-.17,.02),look=(1080,12300,590)); A.update(g_.get('CAM',{})); fc=A.pop('focus',(1122,12385,482)); o=camera(**A); v=o.rotation_quaternion@Vector((0,0,-1)); o.data.dof.focus_distance=(Vector(fc)*U-o.location).dot(v)
    out=g_.get('OUT') or (os.path.expanduser('~/claude-blend/out/re_sonde/film/') if MAC else '/home/claude/work/film/out/')
    if g_.get('CROP'): expose_crop(out+TAG,W_,H_,S_,g_['CROP'],**{k:v for k,v in g_.get('SH',{}).items() if k!='dw'})
    elif g_.get('PLATE'): expose(out+TAG,W_,H_,S_,**g_.get('SH',{}))
    else: shoot(out+TAG+'.exr',W_,H_,S_,**g_.get('SH',{}))

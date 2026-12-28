# the stand itself, seen straight on: five moments of every seat, each light on its own layer. in the browser any seat can be any of them
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
_here=os.path.dirname(os.path.abspath(__file__)); _s=open(_here+'/film_b.py').read().split("LIST=[int(q)")[0]; exec(compile(_s,_here+'/film_b.py','exec'))
from night import masts, TW
for o in list(s.objects):
    if o.name.startswith(('ballslive','heroballs')): bpy.data.objects.remove(o)
for o in list(s.objects):
    if o.name.startswith(('lamps',)) : pass
SL=[o for o in s.objects if o.type=='LIGHT'][0]; SL.lightgroup='sun'; s.world.lightgroup='sky'
lm_=masts(s,K,(),(1,1,1,1))
for a_,e_ in lm_: a_.lightgroup='masts'
az2,el2=math.radians(P.get('az2',197)),math.radians(P.get('el2',10)); S2=sun(-np.array([math.cos(az2)*math.cos(el2),math.sin(az2)*math.cos(el2),math.sin(el2)]),P['sunk'],(1,1,1),.6); S2=S2 or [o for o in s.objects if o.type=='LIGHT' and o is not SL and o.data.type=='SUN'][0]; S2.lightgroup='dawn'
cam.data.lens=29; aim(cam,(*PC[:2],P.get('lens',29),PC[3],PC[4])); s.render.use_motion_blur=False; cam.data.dof.use_dof=False
AMT=[0,.46,.67,.84,1.0]
from lib import groups
ng=groups(['sun','sky','masts','dawn'],P['out'],extra=('Mist',)); FO=[q for q in ng.nodes if q.type=='OUTPUT_FILE'][0]; NM=[i.name for i in FO.file_output_items]; BS=os.path.basename(P['out'])
im=s.render.image_settings
if hasattr(im,'media_type'): im.media_type='IMAGE'
im.file_format='JPEG'
LIST=[int(q) for q in P['f'].split(',')] if ',' in P['f'] else list(range(*map(int,P['f'].split(':'))))
for f in LIST:
    t=time.time()
    if f>=10**6 or t>float(os.environ.get('TX_LIMIT','9e18')) or os.path.exists(f"{P['out']}_{f:04d}.exr") and 'TX_LIMIT' in os.environ: continue
    s.frame_set(f); r_=r.copy(); r_[:,0]=UP+(DN-UP)*np.where(ok,AMT[f],0); feed(pans,f,r0=r_,r1=r_); s.frame_set(f); bpy.context.view_layer.update(); [setattr(i,'name',nm.replace(BS+'_',f'{BS}{f}_')) for i,nm in zip(FO.file_output_items,NM)]; s.render.filepath=f"{P['out']}_{f:04d}.jpg"; bpy.ops.render.render(write_still=True); print('FRAME',f,round(time.time()-t,1),flush=True)
    open(f"{P['out']}_{f:04d}.exr",'w').write('done')

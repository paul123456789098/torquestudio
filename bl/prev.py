import sys; from zones import *
import zones, kit
name=sys.argv[1]; which=[int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 and sys.argv[2]!='-' else None; pct=int(sys.argv[3]) if len(sys.argv)>3 else 42; spp=int(sys.argv[4]) if len(sys.argv)>4 else 20
reset(); gpu(spp); t=time.time(); z=getattr(zones,name)(); s=z.s.blender(name+'_soup') if z.s.c else None; nf=sum(len(o.data.polygons) for o in z.o); print('BUILT',name,round(time.time()-t,1),'s faces',nf,'soup tris',z.s.tris() if z.s.c else 0)
if 'draw' in sys.argv: pass
for o in z.x: o.hide_render=o.get('only','')=='bake'
fl=[]
for i,r in enumerate(z.refs):
    if which is not None and i not in which: continue
    u=sun(r['az'],r['el'],z.light['power'],z.light['color']); sky(r['az'],r['el'],z.light['sky']); camera(r['eye'],r['look'],r['fov'],shift_y=r['shift']); render(f'pv_{name}_{i}',pct,spp,exposure=r['expo']); bpy.data.objects.remove(u,do_unlink=True); fl.append(f'{OUT}/pv_{name}_{i}.jpg')
from PIL import Image
im=[Image.open(f) for f in fl]; W=max(i.width for i in im); c=Image.new('RGB',(W*min(2,len(im)),im[0].height*((len(im)+1)//2)))
for k,i in enumerate(im): c.paste(i,((k%2)*W,(k//2)*im[0].height))
c.save(f'{OUT}/pv_{name}.jpg',quality=88); print('SHEET',c.size)

# the view of the turn with the kiosk unseen by the camera: what lies behind it
import sys; sys.path.insert(0,'/home/claude/work/blend')
import city, passes, bpy
k0=city.kiosk; NEW=[]
def kiosk():
    a=set(bpy.data.objects); k0(); NEW.extend(o.name for o in bpy.data.objects if o not in a)
city.kiosk=kiosk; city.STOPS['L']=dict(city.STOPS['J']); 
ps=city.plate_size
def plate(st,W): return ps('J' if st=='L' else st,W)
city.plate_size=plate; passes.plate_size=plate
g=passes.build
def build(*a):
    city.build(*a)
    for n in NEW:
        o=bpy.data.objects.get(n)
        if o and o.type!='LIGHT': o.visible_camera=False
    print('hidden',len(NEW))
passes.build=build
if sys.argv[1]=='z':
    import zpass; zpass.build=build; zpass.plate_size=plate; zpass.run('L',1248,'/tmp/zl/')
else: passes.render_passes('L',1248,40,24,False,'/tmp/xl/',win=True)

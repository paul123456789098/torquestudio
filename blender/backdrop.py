# what stands behind the table: the studio at night, seen from the eye of the first screen. Runs on the processor: python3 backdrop.py width samples
import sys, os
exec(compile(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'scene.py')).read(),'scene','exec'))
import random
def glow(name,c,s): return emis(name,c,s)
def bar(x,y,z,w,h,m,rz=0):
    me=bpy.data.meshes.new('b'); me.from_pydata([(-w/2,0,-h/2),(w/2,0,-h/2),(w/2,0,h/2),(-w/2,0,h/2)],[],[(0,1,2,3)]); me.materials.append(m); o=link(bpy.data.objects.new('b',me)); o.location=(x,y,z); o.rotation_euler=(0,0,rz); return o
GOLD=(1.,.50,.13); PINK=(1.,.045,.26); VIO=(.34,.05,1.); MINT=(.25,.95,.75); WARM=(1.,.74,.42)
def tubes(place,n,seed,pal,step=.17,k=1.):
    R=random.Random(seed); w=0
    for i in range(n):
        u=(i-(n-1)/2)*step; a=pal(u); 
        if a is None: continue
        c,s=a; h=1.0+1.9*R.random()**1.5; s*=k*(.35+1.1*R.random()); key=(tuple(round(v,2) for v in c),round(s,1)); m=MT.get(key) or MT.setdefault(key,glow('t%d'%len(MT),c,s)); x,y,rz=place(u); bar(x,y,-.74+h/2+.04,.030,h,m,rz)
MT={}
R0=random.Random(11)
def setup(keys=False):
    clear(); M=materials(); world((.004,.003,.007)); tp=M['cloth2']; lt=M['leather']
    fm=Mat('floor',base=(.010,.006,.014),rough=.15,spec=.7); fm.set(rough=fm.rng(fm.noise(1.1,4,.6),.3,.7,.11,.21)); box('floor',(16,15,.02),(0,1,-.76),fm.m)
    dk=Mat('dark',base=(.010,.010,.012),rough=.8).m; box('ceil',(16,15,.02),(0,1,3.1),dk); wl=Mat('w2',base=(.055,.016,.090),rough=.55).m
    for loc,s in (((0,7.35,1.1),(14,.05,3.8)),((6.75,2.5,1.1),(.05,10,3.8)),((-6.75,2.5,1.1),(.05,10,3.8)),((0,-6.4,1.1),(14,.05,3.8))): box('wall',s,loc,wl)
    # north wall: tubes of light, violet at the sides, pink, gold in the middle
    def north(u):
        a=abs(u-.15); q=R0.random()
        if a<1.25: return (GOLD if q<.7 else WARM),3.6*(1-.35*a/1.25)
        if a<1.62: return None
        if a<2.35: return (PINK,3.4) if q<.72 else None
        if a<2.75: return None
        if a<5.2: return (VIO,5.2) if q<.55 else None
        return (PINK,4.) if q<.6 else None
    def east(u):
        q=R0.random(); return None if q>.62 else ((GOLD,3.6) if u<.4 else ((PINK,3.4) if u<2. else (VIO,5.)))
    def south(u):
        q=R0.random(); return None if q>.55 else ((VIO,4.5) if u<-1.4 else ((MINT,1.6) if u<-.6 else (GOLD,3.2)))
    tubes(lambda u:(u,7.27,0),74,3,north)
    tubes(lambda u:(6.68,2.5+u,math.pi/2),50,5,east)
    tubes(lambda u:(0+u,-6.32,0),60,7,south)
    def plane(w,h,loc,rz,mat):
        me=bpy.data.meshes.new('p'); me.from_pydata([(-w/2,0,-h/2),(w/2,0,-h/2),(w/2,0,h/2),(-w/2,0,h/2)],[],[(0,1,2,3)]); uv=me.uv_layers.new()
        for l,q in zip(uv.data,[(0,0),(1,0),(1,1),(0,1)]): l.uv=q
        me.materials.append(mat); o=link(bpy.data.objects.new('p',me)); o.location=loc; o.rotation_euler=(0,0,rz)
    plane(7.5,3.0,(-6.68,3.2,.75),math.pi/2,emis('slots',(1,1,1),1.3,'slots.png'))
    tr=Mat('truss',base=(.02,.02,.022),rough=.4,metal=.6).m
    for x in (-3.4,-1.2,1.2,3.4):
        for dz in (0,.24): box('t',(.045,13,.045),(x,.8,2.55+dz),tr)
    for y in (-3.5,-1.2,1.1,3.4,5.7): box('t2',(9,.045,.045),(0,y,2.8),tr)
    for i,(x,y) in enumerate(((-2.35,2.55),(2.45,2.85),(-.75,4.7),(1.25,5.2),(4.3,4.6),(-3.6,4.9),(-3.3,-1.6),(3.4,-1.5))):
        octa('o%d'%i,(x,y+.1,1.25+.13*((i*7)%3)),.95,(x,y,0),13)
        bpy.ops.mesh.primitive_cylinder_add(radius=.95,depth=.05,vertices=64,location=(x,y,-.03)); o=bpy.context.object; o.scale=(1,.72,1); o.data.materials.append(tp)
        bpy.ops.mesh.primitive_cylinder_add(radius=.055,depth=.70,vertices=32,location=(x,y,-.41)); bpy.context.object.data.materials.append(M['brass'])
        if y>0: person((x+.05*((i*5)%3-1),y+.86,0),math.pi+.12*((i*3)%3-1),i,M)
        bpy.ops.mesh.primitive_torus_add(major_radius=.96,minor_radius=.05,location=(x,y,0),major_segments=64); r=bpy.context.object; r.scale=(1,.73,1); r.data.materials.append(lt); bpy.ops.object.shade_smooth()
W=int(sys.argv[1]) if len(sys.argv)>1 else 1024; N=int(sys.argv[2]) if len(sys.argv)>2 else 32; what=sys.argv[3] if len(sys.argv)>3 else 'back2'
setup(); e=math.radians(22); c=bpy.data.cameras.new('pano'); c.type='PANO'; c.panorama_type='EQUIRECTANGULAR'; c.clip_start=.01; o=link(bpy.data.objects.new('pano',c)); o.rotation_euler=(math.pi/2,0,0); bpy.context.scene.camera=o
o.location=(0,-2.08*math.cos(e),.05+2.08*math.sin(e)) if what.startswith('back') else (0,0,.17)      # the eye of the first screen, or the middle of the wheel for what it mirrors
for i in range(8):
    for z in [bpy.data.objects['o%d'%i]]+list(bpy.data.objects['o%d'%i].children_recursive):
        z.visible_glossy=False
        if i>5: z.visible_camera=False
render(what,W,W//2,N,0,'OPEN_EXR')

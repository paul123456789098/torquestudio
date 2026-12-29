# the front of the scanner above its mouth, taken by the same camera as the belt: the lens is only shifted up. black sheet, and the same sheet painted white (the light on the lettering)
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); sys.path.insert(0,os.path.join(H,'..','geo'))
import bpy,numpy as np,math
from look import *; import look, exit as X
Y0,Y1=190.,354.; ZF=-160.; W0=940.; TOP,LOW=-729,200       # panel from y0 to y1, its front; the picture reaches from TOP to LOW in pixels of the film
def sheet_paint(col,r=.40,name='sheetp',sp=.5):
    """powder coat: a fine even orange peel, clean"""
    g=G(name); p=g.map(g.co(),(MM,MM,MM)); n=g.noise(p,1.15,2.,.5); n2=g.noise(p,.012,3.); return g.out(g.pbr(col,g.mad(n2,.07,r-.035),0.,g.bump(n,.00045,.42),Specular_IOR_Level=sp))
class Shot:
    def __init__(self,sh,gpu):
        self.sh=sh; b,T,bg,_=X.build(()); q=np.load(os.path.join(H,'q_exit.npy')); o,self.move,_,_,_=X.curtain_mesh(q[0],strip_rubber()); s=-345.; i=(s+404.)/11.75+26; self.move(q[int(i)]); X.place(s,T,b,bg)
        for n in('hood',): bpy.data.objects.remove(bpy.data.objects[n],do_unlink=True)
        self.dark=sheet_paint((.0045,.0048,.0054),.50,sp=.22); self.white=sheet_paint((.86,.865,.86),.55,'sheetw',.3)
        self.p=slab('panel',(W0,Y1-Y0-1.2,260.),(0,(Y0+Y1)/2+.6,ZF-130.),self.dark,3.2,'x',6)
        co=bpy.data.collections.new('front'); co.objects.link(self.p); self.lamps=[]
        def link(o): o.light_linking.receiver_collection=co; self.lamps.append(o); return o
        # the white room he stands in, seen by the edge of the sheet only; and a wide soft light on its face
        a=quad('cyc',(0,900.,-1500),(4200,2600),emis(2.3,(1,1,1),'cyc'),look=(0,500,0)); a.visible_camera=False; link(a)
        l=area('face',(-760,980,980),(1500,900),sh.get('face',520.),(40,250,-160),(1.,.985,.965)); link(l)
        cam=camera(**X.CAM); d=cam.data; h=LOW-TOP; d.sensor_fit='HORIZONTAL'; d.shift_y=(540-(TOP+LOW)/2)/1920.; at=Vector(B(np.array(X.CAM['at'],float))*S); fw=(Vector(B(np.array(X.CAM['look'],float))*S)-at).normalized(); d.dof.focus_distance=(Vector(B(np.array([0,30.,-150.]))*S)-at).dot(fw)
        w=sh['w']; self.sc=cycles(sh['spp'],w,round(w*h/1920.),gpu)
    def frame(self,f,path):
        sc=self.sc; sc.render.film_transparent=False
        if f<2: self.p.data.materials[0]=(self.dark,self.white)[f]; exr(sc,path); bpy.ops.render.render(write_still=True); return
        # f=2: where the sheet is
        for o in bpy.context.scene.objects:
            if o is not self.p and o.type=='MESH': o.visible_camera=False
        self.p.data.materials[0]=emis(1.,(1,1,1),'one'); sc.render.film_transparent=True; bpy.context.scene.world.node_tree.nodes['Background'].inputs[1].default_value=0.; k=sc.cycles.samples; sc.cycles.samples=32; exr(sc,path); bpy.ops.render.render(write_still=True); sc.cycles.samples=k

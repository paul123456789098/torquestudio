# a tumbling gold coin, half a turn in 36 pictures: the page throws handfuls of them out of the machine
import sys,os,math,time;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from sign import *
T0=time.time();a=dict(x.split('=') for x in sys.argv[sys.argv.index('--')+1:]) if '--' in sys.argv else {}
F=lambda k,d:float(a.get(k,d));N=int(a.get('n',36));PX=int(a.get('px',240));OUT=a.get('out',HERE+'out/coin_%02d.exr')
reset();S=5.;cg=gold('coins',.17,scr_=.3);cr=.112*S/.985;o=link(mesh('coin',{2:cg,3:cg}))
w=bpy.data.worlds.new('w');bpy.context.scene.world=w;w.use_nodes=True;t=w.node_tree;bg=t.nodes['Background'];tc=t.nodes.new('ShaderNodeTexCoord');sx=t.nodes.new('ShaderNodeSeparateXYZ');t.links.new(tc.outputs['Generated'],sx.inputs[0]);cr_=t.nodes.new('ShaderNodeValToRGB');mr=t.nodes.new('ShaderNodeMapRange');mr.inputs[1].default_value=-1.;mr.inputs[2].default_value=1.;t.links.new(sx.outputs[2],mr.inputs[0]);t.links.new(mr.outputs[0],cr_.inputs[0]);e=cr_.color_ramp.elements;e[0].color=(.34,.15,.07,1);e[1].color=(1.,.74,.42,1);e.new(.45).color=(.46,.25,.12,1);e.new(.62).color=(.62,.40,.24,1);t.links.new(cr_.outputs[0],bg.inputs[0]);bg.inputs[1].default_value=F('env_k',.34)
area((-5.5,-3.0,2.5),(0,0,0),2.5,8.0,(1.,.22,.24),6.,'l');area((0,-16,3),(0,0,0),12.,9.,(1.,.76,.46),1.5,'f');area((-3.,-9,9),(0,0,0),7.,5.,(1.,.82,.58),3.2,'g');area((2.,-8,-9),(0,0,0),7.,4.,(1.,.58,.34),1.6,'h');area((5.5,-2.5,2.0),(0,0,0),2.5,8.0,(.42,.24,1.),11.,'r');area((0.0,-2.5,6.0),(0,0,0),9.0,1.75,(1.,.86,.66),13.,'t');area((-1.25,-8.0,2.5),(0,0,0),3.5,2.5,(1.,.80,.58),7.,'k');area((1.0,-3.5,-6.0),(0,0,0),7.0,2.0,(1.,.62,.36),3.,'b')
cam=bpy.data.cameras.new('c');cam.type='ORTHO';cam.ortho_scale=.112*S*2*1.10;c=link(bpy.data.objects.new('c',cam));c.matrix_world=Matrix.Translation((0,-12,0))@Matrix.Rotation(math.pi/2,4,'X');s=bpy.context.scene;s.camera=c;s.render.resolution_x=PX;s.render.resolution_y=PX;s.render.resolution_percentage=100;s.render.film_transparent=True
for k in range(N):
    th=(k+.5)/N*math.pi;o.matrix_world=Matrix.Rotation(math.radians(9),4,'Y')@Matrix.Rotation(th,4,'X')@Matrix.Rotation(math.radians(7),4,'Y')@Matrix.Rotation(-math.pi/2,4,'X')@Matrix.Scale(cr,4)
    render(OUT%k,int(a.get('spp',40)),'CPU',z=False,thr=.02,bounces=6)
print('done',round(time.time()-T0,1),'s')

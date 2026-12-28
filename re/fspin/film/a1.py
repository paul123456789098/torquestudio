import sys,os,time
SRC=os.path.abspath('film.py'); exec(compile(open('film.py').read(),'film.py','exec'))
W,H,S=640,350,int(sys.argv[1]) if len(sys.argv)>1 else 64
sc=reset(False,S); sc.cycles.volume_bounces=1; sc.cycles.volume_max_steps=128; sc.cycles.sample_clamp_direct=0; build(); [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.name in('shutter','kerb')]
door(3.4,.42); vol(.05,.6)
c=(.95,.97,1.); area('in1',(-1.,5.4,1.6),(5.,2.6),900,c,(-1.,3.4,.1)); area('key',(-1.6,-2.6,2.6),(1.8,1.2),14,(1.,.93,.84),(0,0,.4))
box('back',(-6,6.2,0),(4,6.3,4),emis('bk',(1,1,1),1.5))
cam=camera(yaw=27.,dist=3.75,h=.60,tgt=(-.45,0,.47),lens=40.); cam.data.dof.use_dof=True; cam.data.dof.focus_distance=3.35; cam.data.dof.aperture_fstop=1.0; cam.data.dof.aperture_ratio=1.6
exr('/tmp/a1.exr',W,H)

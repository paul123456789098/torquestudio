import sys,os
B='/home/claude/film/bl'
exec(compile(open(B+'/desk.py').read(),'desk','exec')); exec(compile(open(B+'/props.py').read(),'props','exec'))
sc=start(560,560,int(sys.argv[1]) if len(sys.argv)>1 else 24); d=Top(60,460,2400,2800); sip(256/PX,-2596/PX,.0,rot=math.radians(-60)); d.table(wood()); [bpy.context.view_layer.lightgroups.add(name=g) for g in ('sun','sky')]
s=sun((756/PX,-1720/PX),50,24,1.15,kelvin(4300),36.,700.); s.data.energy*=11.1; k=area((756/PX,-43,100),(756/PX,-43,0),(60,124),66000,(.66,.82,1.),'sky'); k.visible_glossy=False; world('interior',5.4,.8); bpy.context.scene.world.lightgroup='sky'
c=above(256+20,2596+30,420); shoot('/tmp/n/d/sip.exr')

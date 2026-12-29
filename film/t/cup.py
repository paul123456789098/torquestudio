import sys,os
exec(compile(open('/home/claude/film/bl/desk.py').read(),'desk','exec')); exec(compile(open('/home/claude/film/bl/props.py').read(),'props','exec'))
sc=start(420,420,24); d=Top(5400,5700,-120,300); cup(5548/PX,-236/PX,.0,rot=math.radians(-118)); d.table(wood()); cx=2700/PX; [bpy.context.view_layer.lightgroups.add(name=g) for g in ('sun','sky')]; sun((cx,-10),38,131,1.15); k=area((cx-30,20,95),(cx,-10,0),(170,70),62000,(.78,.89,1.),'sky'); k.visible_glossy=False; window(5548/PX-17,-236/PX+19,24,30); world('interior',0.,1.6); m=[n for n in bpy.context.scene.world.node_tree.nodes if n.type=='MAPPING'][0]
for i,r in enumerate([(.62,.25,.7),(.62,.25,2.3),(.62,.25,3.9),(.62,.25,5.4),(-.5,.2,.7),(-.5,.2,2.3),(1.0,0.,.7),(1.,0.,3.)]):
    m.inputs['Rotation'].default_value=r; c=above(5548,236,360); shoot('/tmp/n/d/cu_%d.exr'%i)

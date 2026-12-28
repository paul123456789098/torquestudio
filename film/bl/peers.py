# five organs on the same table, one lamp; and the last frame: the heart in front of the ring, straight on
import os,sys
_h=globals().get('FILM_BL') or (os.path.expanduser('~/claude-blend/assets/re_vera/film/bl') if sys.platform=='darwin' else '/home/claude/film/bl')
exec(compile(open(_h+'/film.py').read(),'film','exec'))
ORG_=['heart','lungs','brain','kidneys','gut']
def lamps(state):
    """0: the ring and what the room gives; 1: the lamp in the hand"""
    for o in bpy.data.objects:
        if o.type=='LIGHT': o.hide_render=(o.lightgroup=='key')!=(state==1)
        if o.name in('ring',): o.hide_render=state==1
def organ_block(k,mp,mb,mc):
    return carved('block.npz' if k==0 else ORG_[k]+'.npz',mp,mb,mc)
class Peers:
    def __init__(s):
        o,dr,sp,sh,kn=build(); ring(z=12.4,R=11.4); night(1.); wall(); s.o=o; s.m=list(o.data.materials); s.k=0; s.c=cam((4,-128,22),(0,0,10.2),85,3.2,(0,-4.4,10),shift=(-.205,.0)); s.kn=kn
        for q in kn.children: q.hide_render=True
    def show(s,k,state):
        if k!=s.k: me=s.o.data; bpy.data.objects.remove(s.o); bpy.data.meshes.remove(me); s.o=organ_block(k,*s.m); s.k=k
        lamps(state)
def footcam(c): setcam(c,(0,-150,13.6),(0,0,13.1),85,4.,(0,-4.2,10),(0,0))

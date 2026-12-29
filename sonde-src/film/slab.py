# SLAB: the side of a server that goes by right in front of the lens and takes the picture with it. One orange, one bone
import sys,os; sys.path.insert(0,os.path.expanduser('~/claude-blend/assets/re_sonde/film') if os.path.isdir(os.path.expanduser('~/claude-blend')) else '/home/claude/work/film')
g_=globals(); W_=g_.get('W',1440); H_=g_.get('H',150); S_=g_.get('S',16); TAG=g_.get('TAG','sl'); COL=g_.get('COL','orange')
from fx import *
import racks
def build():
    if COL=='orange': surf('slab',(.84,.066,.010),.34,smudge=.05,dust=.05,scr=.34,finger=.16,tile=420,orange=.30,edge=.45,ecol=(.50,.49,.47),coat=.14,var=.06,dcol=(.30,.20,.14))
    else: surf('slab',(.62,.595,.53),.36,smudge=.05,dust=.07,scr=.34,finger=.16,tile=420,orange=.35,edge=.45,ecol=(.26,.25,.23),coat=.12,var=.06,dcol=(.30,.28,.25))
    surf('tick',(.86,.84,.79),.5,smudge=.04); surf('scrw',(.46,.46,.47),.28,1,smudge=.12,scr=.5,tile=40); surf('gapk',(.004,.004,.005),.8); L=1500.
    G=Group('slab'); G.add(box(L,60,88,1.3,4,(0,30,44)),'slab'); G.add(box(L,63,2.4,.9,3,(0,29.4,89.1)),'slab'); G.add(box(L,.3,.5,0,1,(0,-.05,87.4)),'gapk')
    for k in range(-6,7): G.add(screw(2.9,1.0,(k*118+22,0,12.)),'scrw')
    if COL=='orange':
        for k in range(-60,61):
            h=9. if k%10==0 else 6. if k%5==0 else 3.6; G.add(box(1.05 if k%10==0 else .7,.12,h,0,1,(k*13.4-30,-.04,86.2-h/2)),'tick')
    return G.build(angle=36)
if g_.get('RUN',1):
    reset(); racks.mats(); build(); s=bpy.context.scene; s.render.film_transparent=True; VW_=1109.; zc=46.
    a=area((-420,-460,560),(-160,0,60),(700,260),260.,(1,1,1)); a2=area((460,-520,520),(300,0,60),(600,220),150.,(1,1,1)); c=area((0,-1500,150),(0,0,46),(1700,160),46.,(1,1,1)); b=area((120,-420,-420),(60,0,40),(1100,200),70.,(1,1,1)); group('top',[a,a2,c]); group('low',[b])
    o=lens((0,-5200,zc),(0,0,zc),36*5200/VW_,.95,focus=(0,0,zc)); out=g_.get('OUT') or (os.path.expanduser('~/claude-blend/out/re_sonde/film/') if MAC else '/home/claude/work/film/out/')
    if g_.get('PLATE'): expose(out+TAG,W_,H_,S_,depth=False,**g_.get('SH',{}))
    else: shoot(out+TAG+'.exr',W_,H_,S_,**g_.get('SH',{}))

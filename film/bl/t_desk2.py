FILM_BL=FILM+'/bl'; exec(compile(open(FILM_BL+'/desk.py').read(),'desk','exec')); exec(compile(open(FILM_BL+'/desk2.py').read(),'desk2','exec')); sc=start(2560,1440,48); desk2(); SUN=[o for o in bpy.data.objects if o.type=='LIGHT' and o.lightgroup=='sun']; SKY=[o for o in bpy.data.objects if (o.type=='LIGHT' and o.lightgroup=='sky') or o.name.startswith('card')]; c=tile2(0)
def lamp(u):
    k=int(u)
    for o in SUN: o.hide_render=k%2==0
    for o in SKY: o.hide_render=k%2==1
    c.location=(756/PX,-(TH_*(k//2+.5)-10)/PX,120)
FINISHED=roll('desk2',[(k,k) for k in range(8)],lamp,c,left=left)

# the first frame under four lamps: the room with the ring, and the hand lamp in three places; from the front, from 4.5 and from 2.25 degrees to each side, for the walk of the head
FILM_BL=FILM+'/bl'; exec(compile(open(FILM_BL+'/film.py').read(),'film','exec')); sc=start(2560,1440,64); sc.cycles.adaptive_threshold=.018; st,c=theset(); KL=[o for o in bpy.data.objects if o.type=='LIGHT' and o.lightgroup=='key'][0]; P0=KL.location.copy(); R0=KL.rotation_euler.copy()
def lamp(u):
    a,k=int(u)//4,int(u)%4; aim_=Vector((0,-1,8)); orbit(c,(0.,-4.5,4.5,-2.25,2.25)[a])
    for o in bpy.data.objects:
        if o.type=='LIGHT': o.hide_render=(o.lightgroup=='key')!=(k>0)
        if o.name=='ring': o.hide_render=k>0
    if k: p=[P0,Vector((6,-58,62)),Vector((52,-36,30))][k-1]; KL.location=p; KL.rotation_euler=(aim_-p).to_track_quat('-Z','Y').to_euler()
FINISHED=roll('lamps',[(k,k) for k in range(20)],lamp,c,left=left,need=24)

# the first frame under four lamps: the room with the ring, and the hand lamp in three places
FILM_BL=FILM+'/bl'; exec(compile(open(FILM_BL+'/film.py').read(),'film','exec')); sc=start(2560,1440,120); sc.cycles.adaptive_threshold=.012; st,c=theset(); push(c,0.); KL=[o for o in bpy.data.objects if o.type=='LIGHT' and o.lightgroup=='key'][0]; P0=KL.location.copy(); R0=KL.rotation_euler.copy()
def lamp(u):
    k=int(u); aim_=Vector((0,-1,8))
    for o in bpy.data.objects:
        if o.type=='LIGHT': o.hide_render=(o.lightgroup=='key')!=(k>0)
        if o.name=='ring': o.hide_render=k>0
    if k: p=[P0,Vector((6,-58,62)),Vector((52,-36,30))][k-1]; KL.location=p; KL.rotation_euler=(aim_-p).to_track_quat('-Z','Y').to_euler()
FINISHED=roll('lamps',[(k,k) for k in range(4)],lamp,c,left=left,need=30)

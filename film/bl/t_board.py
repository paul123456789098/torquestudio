# fronts of six different shelf boards, seen straight on: one of them passes the lens at every joint. key 0: light of the room, 1: the sun through the window
FILM_BL=FILM+'/bl'; exec(compile(open(FILM_BL+'/cabinet.py').read(),'cabinet','exec')); sc=start(2560,1440,64); lp=shelf_paint()
for i in range(6): z=(2.5-i)*3.5; box('shelf%d'%i,-60,60,-11.,BACK,z-BT_/2,z+BT_/2,lp,.10)
n0=set(bpy.data.objects); daylight(0,1.); D_=Vector((-.62,-.60,.42)).normalized(); P_=Vector((0,-6,0))+D_*170; M_=Matrix.Translation(P_)@Matrix.Rotation(math.radians(-38),4,D_)@Matrix.Translation(-P_)   # the window hangs a little askew to the boards: its shadow falls on every one in another place
for o in set(bpy.data.objects)-n0:
    if o.type=='MESH': o.matrix_world=M_@o.matrix_world
SUN=[o for o in set(bpy.data.objects)-n0 if o.type=='LIGHT']; SKY=[area((30,-150,96),(0,0,0),(160,160),150000,(.66,.83,1.),'sky'),area((-140,-60,36),(0,0,0),(60,170),40000,(.85,.93,1.))]
c=cam((0,-112,0),(0,0,0),100,None); c.data.type='ORTHO'; c.data.ortho_scale=37.8
def at(u):
    k=int(u); c.rotation_mode='XYZ'; c.location=(0,-116,0); c.rotation_euler=(math.pi/2,0,0)
    for o in SUN: o.hide_render=k==0
    for o in SKY: o.hide_render=k==1
FINISHED=roll('board3',[(0,0),(1,1)],at,c,left=left)

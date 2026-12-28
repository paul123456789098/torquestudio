# the front of a shelf board, seen straight on: it passes the lens between two scenes
FILM_BL=FILM+'/bl'; exec(compile(open(FILM_BL+'/cabinet.py').read(),'cabinet','exec')); sc=start(2560,1440,160); C=Cabinet(); daylight(-34,1.); area((30,-150,60),(0,0,-36),(160,160),150000,(.66,.83,1.),'sky'); area((-140,-60,0),(0,0,-36),(60,170),40000,(.85,.93,1.)); c=cam((0,-112,0),(0,0,0),100,None); c.data.type='ORTHO'; c.data.ortho_scale=37.8
def at(u): c.rotation_mode='XYZ'; c.location=(0,-116,-OPEN-BT_/2-BAY); c.rotation_euler=(math.pi/2,0,0)
FINISHED=roll('board',[(0,0.)],at,c,left=left)

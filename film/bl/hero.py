# the first shot: night, one lamp ring, a heart cut out of six volumes
import os,sys
_h=os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else os.path.expanduser('~/claude-blend/assets/re_vera/film/bl')
exec(compile(open(_h+'/stage.py').read(),'stage','exec'))
def build(block='block.npz',drape='drape.npy'):
    mp=paper(prn=TEX+'/print.png'); mb=board(); mc=cloth('cover',None,.055,True,sheen=.10,dust=.10); o=carved(block,mp,mb,mc); r=math.radians(-.6)
    dr=cloth_sheet(drape,cloth('drape',srgb('#1f5f9c'),.062,sheen=.16,bumpk=.7,wear=0.,rough=.92,dust=.03))
    sp=spine(dict(t=3.62,W=21.4),cloth('spine',CLOTH[0],.055,stamp=TEX+'/stamp.png',wear=.45,sheen=.10)); sp.rotation_euler=(0,0,r)
    sh=shavings(mp,drape); ms=steel(); kn=scalpel(ms,(23.5,-17.6,.95),math.radians(158),(math.radians(24),math.radians(-1.5))); return o,dr,sp,sh,kn
def ring(y=22.,z=11.4,R=10.6,k=190,col=(.45,.82,1.),seen=14.):
    a=torus('ring',R,.30,(0,y,z),(math.pi/2,0,0),emit('ring',col,k,seen)); a.lightgroup='ring'; b=torus('house',R+.02,.62,(0,y+.75,z),(math.pi/2,0,0),plain('house',(.02,.022,.025),.35,.6)); return a
def night(key=1.):
    area((-52,-30,37),(0,-1,8),(8,8),26000*key,kelvin(3900),'key',spread=math.radians(64)); area((-10,-20,95),(0,0,8),(60,50),8500,(.42,.62,1.),'sky'); area((70,-30,30),(0,0,8),(30,60),13000,(.35,.55,1.),'fill'); area((36,60,40),(0,0,10),(20,20),26000,kelvin(4300),'back')
def wall():
    area((0,60,14),(0,130,16),(50,50),9000,(.18,.45,1.),'wall'); w=rawmesh('wall',[(-300,130,-40),(300,130,-40),(300,130,240),(-300,130,240)],[(0,1,2,3)],None,None,(plain('wall',srgb('#2a5078'),.8),)); return w
if __name__=='__main__' or globals().get('GO'):
    W=int(os.environ.get('W','960')); S=int(os.environ.get('S','40')); out=os.environ.get('O','/home/claude/film/look/h1.exr'); t=time.time()
    sc=start(W,W*9//16,S); 
    for g in ('key','sky','fill','back','ring','wall'): bpy.context.view_layer.lightgroups.add(name=g)
    build(); ring(); night(); wall(); cx,cy,cz=[float(q) for q in os.environ.get('C','7,-130,24').split(',')]; tx,ty,tz=[float(q) for q in os.environ.get('A','0,0,9.4').split(',')]; fx=[float(q) for q in os.environ.get('F','-.5,-4.2,10').split(',')]
    cam((cx,cy,cz),(tx,ty,tz),float(os.environ.get('MM','85')),float(os.environ.get('FS','2.8')),fx,shift=tuple(float(q) for q in os.environ.get('SH','-.15,.02').split(','))); print('built %.0fs'%(time.time()-t),flush=True); shoot(out,multi=True)

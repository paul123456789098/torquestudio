# INSTALL, calm: the same monitor on its trolley, whole, in front of a plain wall. Sun through a window on the right, shade for the words on the left
import sys,os; sys.path.insert(0,os.path.expanduser('~/claude-blend/assets/re_sonde/film') if os.path.isdir(os.path.expanduser('~/claude-blend')) else '/home/claude/work/film')
g_=globals(); RUNK=g_.get('RUN',1); g_['RUN']=0
from fx import *
g_['kCUP_']=268
exec(compile(open(HERE+'/cart.py').read(),'cart','exec'),g_)
def kmats():
    cmats(); surf('mon',(.020,.021,.024),.40,smudge=.05,scr=.10,dust=.05,finger=.14,tile=420,orange=.10,edge=.3,ecol=(.10,.10,.10),dcol=(.10,.10,.10)); surf('monb',(.56,.54,.485),.42,smudge=.05,scr=.05,dust=.03,finger=.05,tile=520,orange=.08,edge=.2,dcol=(.30,.28,.25),var=.05)
    surf('keyc',(.56,.54,.48),.44,smudge=.06,finger=.16,dust=.06,tile=200,var=.10); surf('keyd',(.20,.196,.186),.44,smudge=.06,finger=.16,dust=.06,tile=200); surf('keyo',(.78,.085,.010),.38,finger=.14,tile=200); surf('scr',(.0030,.0032,.0036),.085,smudge=.014,finger=.05,dust=.0,tile=640,spec=.55)
    surf('wallq',g_.get('kWALL',(.205,.192,.168)),.82,smudge=.05,scr=.0,dust=.0,finger=.0,tile=2600,orange=.9,var=g_.get('kVAR',.05)); surf('gobo',(.02,.02,.02),.9)
def wall(): G=Group('wallq'); G.add(box(9000,40,5200,0,1,(CX,CY+g_.get('kBACK',620.)+20,1500)),'wallq'); return G.build()
def window(d,T,L):
    """the frame of a tall window somewhere behind the camera: only its shadow is in the picture"""
    n=Vector(d).normalized(); u=Vector((0,0,1)).cross(n).normalized(); u=-u; v=n.cross(u); v=v if v.z>0 else -v; cw,chh,bar=g_.get('kPANE',(430.,520.,46.)); nx,nz=g_.get('kN',(4,4)); H=[rr(cw,chh,3,(i-(nx-1)/2)*(cw+bar),(j-(nz-1)/2)*(chh+bar),3) for i in range(nx) for j in range(nz)]
    G=Group('gob'); G.add(plate([rr(9000,9000,4,0,0,3)]+H,24,.5,1,'XZ',(0,0,0)),'gobo'); o=G.build(); o.matrix_world=Matrix((( u.x,n.x,v.x,0),(u.y,n.y,v.y,0),(u.z,n.z,v.z,0),(0,0,0,1))); o.location=(Vector(T)-n*L)*U; o.visible_camera=False; o.visible_glossy=False; o.visible_diffuse=False; return o
if RUNK:
    reset(); clear('glass'); hall.mats(); racks.mats(); bedset.mats(); kmats(); wall(); cart()
    d=g_.get('kDIR',(.60,.62,-.42)); s=sun(Vector(d).normalized(),g_.get('kSUN',5.2),(1.,.86,.66),math.radians(g_.get('kANG',1.1))); group('sun',[s]); window(d,g_.get('kT',(CX+250,CY,CZ+60)),2600)
    group('sky',[area((CX-1500,CY-2300,2500),(CX,CY,CZ),(1700,1300),g_.get('kSKY',380.),(.72,.84,1.),math.radians(120))])
    A=dict(x=CX-330,y=CY-1455,z=1420,mm=36,f=5.6,shift=(-.198,-.002),look=(CX-10,CY,1262)); A.update(g_.get('CAM',{})); o=camera(**A); v=o.rotation_quaternion@Vector((0,0,-1)); o.data.dof.focus_distance=(Vector((CX,CY-20,CZ))*U-o.location).dot(v)
    out=g_.get('OUT') or (os.path.expanduser('~/claude-blend/out/re_sonde/film/') if MAC else '/home/claude/work/film/out/')
    if g_.get('PLATE'): expose(out+TAG,W_,H_,S_,**g_.get('SH',{}))
    else: shoot(out+TAG+'.exr',W_,H_,S_,**g_.get('SH',{}))

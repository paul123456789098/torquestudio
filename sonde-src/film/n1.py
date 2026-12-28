# N1 hero: the whole hall at night, one bed in the middle of the aisle
import sys,os; sys.path.insert(0,os.path.expanduser('~/claude-blend/assets/re_sonde/film') if os.path.isdir(os.path.expanduser('~/claude-blend')) else '/home/claude/work/film')
from fx import *
import racks,hall,bedset
g_=globals(); W_=g_.get('W',760); H_=g_.get('H',410); S_=g_.get('S',48); TAG=g_.get('TAG','a')
CLOSED=((-1,0),(-1,1),(-1,2),(-1,3))
PATH=[dict(x=0,y=0,z=1350,shift=(-.16,.10)),dict(x=-330,y=1250,z=1330,shift=(-.15,.085)),dict(x=-700,y=2500,z=1305,shift=(-.135,.065)),dict(x=-1100,y=3750,z=1280,shift=(-.12,.043)),dict(x=-1500,y=5000,z=1260,shift=(-.10,.02))]
def build(lite=False):
    reset(); clear('glass'); hall.mats(); racks.mats(); bedset.mats(); hall.shell(CLOSED); hall.rows(variants=3 if lite else 6)
    c,s,L=bedset.make(); BY=12000
    b=inst(c,(-250,BY,0),math.pi); q=inst(s,(1080,BY+330,0),0)
    hall.props(); D.objects['slip'].location=(-300*U,(BY-1000)*U,0); return BY,L
AZ,EL=math.radians(2.5),math.radians(22.5); MOON=Vector((-math.sin(AZ)*math.cos(EL),-math.cos(AZ)*math.cos(EL),-math.sin(EL)))
def night(moon=9.,sky=300.,lamp=1.,haze=0.,L=None,BY=12000):
    m=sun(MOON,moon,(.50,.68,1.),.010); K=hall.skylight(sky,closed=CLOSED,wbig=sky*6); hall.SKY['k'].outputs[0].default_value=1.6*sky/300; hall.SKY['c'].outputs[0].default_value=(.36,.56,1.,1)
    lx,ly,lz,r=L; p=point((1080+lx,BY+330+ly,lz),r*1.02,150*lamp,(1.,.52,.20)); bedset.LAMPN['m'].inputs['Emission Strength'].default_value=26*lamp
    if haze: hall.haze(haze)
    group('night',[m]+K+[o for o in D.objects if o.name.startswith(('skyc','bigsky'))]); group('lamp',[p]+[o for o in D.objects if o.name.startswith('globe')]); R=[o for c in D.collections if c.name.startswith('rack') for o in c.objects]+[o for o in D.objects if o.name.startswith(('b_','bg_'))]; group('led',[o for o in R if not o.name.startswith(('glow_','bg_'))]); group('glow',[o for o in R if o.name.startswith(('glow_','bg_'))])
def camera(y=0,x=0,z=1350,mm=30,f=2.4,BY=12000,shift=(-.16,.10),look=None):
    return lens((x,y,z),look or (x,y+1000,z),mm,f,(0,BY,700),shift)
if g_.get('RUN',1):
    lite=g_.get('LITE',0); BY,L=build(lite); night(L=L,**g_.get('NIGHT',{})); camera(**g_.get('CAM',{}))
    out=g_.get('OUT') or (os.path.expanduser('~/claude-blend/out/re_sonde/film/') if MAC else '/home/claude/work/film/out/'); os.makedirs(out,exist_ok=True)
    if g_.get('PLATE'): expose(out+f'n1_{TAG}',W_,H_,S_,**g_.get('SH',{}))
    else: shoot(out+f'n1_{TAG}.exr',W_,H_,S_,**g_.get('SH',{}))

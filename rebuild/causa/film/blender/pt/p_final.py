# shot 9. Morning again, the beam is level
exec(compile(open(os.path.expanduser('~/claude-blend/assets/re_causa/film/lib.py')).read(),'lib','exec')) if 'Mt' not in globals() else None
exec(compile(open(AS+'world.py').read().replace('from lib import *',''),'world','exec')); exec(compile(open(AS+'journey.py').read(),'journey','exec')); exec(compile(open(AS+'pj.py').read(),'pj','exec'))
IN=9; SPP,GPU,FR=CFG.get('spp',40),CFG.get('gpu',True),CFG.get('frames',list(range(IN+31))); Y0=3.4
SUN_=dict(el=6.2,az=112.); sc=reset(GPU,SPP,CFG.get('thr',.022)); sky(SUN_['el'],SUN_['az'],strength=.40,sun=8.5,col=(1.,.60,.34),cseed=11.4,ccol=(1.5,1.02,.92),cloud=1.)
D=24.; c_=CFG.get('coarse'); corridor(-20.,14.5,5.2,31.,.07 if c_ else .024,extra=prints([(-1.3,6.4),(-2.1,9.6),(-2.6,13.4),(-1.9,18.)],seed=8)); water(); surf(); debris(); headland(-1); headland(1,1500.,9); far_figures(); people([('manA',-6.9,43.,-.035,12.),('manB',-5.8,43.5,-.035,-8.),('dog',-7.9,42.6,-.02,-60.)]); gull(((5.5,60,30.,1.),(7.2,63,31.6,.95),(3.6,70,33.,.9))); log('place')
S=Balance(D,rows=1,text=(),rails=((-60.,-59.),)); S.rods.hide_render=True; ink=concrete('ink','#2a2825','#57534c','#141312',5.,k=.5,wear=.35,pores=.5,rough=.7); mast(('Ready','to end','the chase?'),-6.35,30.5,20.4,2.55,ink)
nw=block('near',-9.6,7.,11.,141.,y=5.75,t=.8)
def tilt(X): return math.radians(-9.)*math.copysign(float(ss(0,1,min(1,abs(X)*1.05))),X) if X else 0.
cam=pcam((0,Y0,1.15),focus=D-Y0); log('scene')
def pose(k):
    X=(k-IN-14)/16. if k>=IN else 0.; th=tilt(X); S.tip(th); S.roll(X*11.8,th); q=min(k,IN); u=1-float(ss(0.,1.,q/IN)**.9); s_=math.copysign(float(ss(.12,1.,abs(X))),X)*5.2 if k>=IN else 0.; cam.location=(-9.8*u+s_,Y0,1.15+.86*u); nw.hide_render=k>=IN; return dict(X=X,th=th,sun=[SUN_['el'],SUN_['az']],ev=-.95)
film(CFG.get('name','pt_final'),FR,pose,W,H,CFG.get('budget',520.))

# shot 9. Morning again, the beam is level
exec(compile(open(os.path.expanduser('~/claude-blend/assets/re_causa/film/lib.py')).read(),'lib','exec')) if 'Mt' not in globals() else None
exec(compile(open(AS+'world.py').read().replace('from lib import *',''),'world','exec')); exec(compile(open(AS+'journey.py').read(),'journey','exec'))
IN=9; W,H,SPP,GPU,FR=CFG.get('w',2112),CFG.get('h',1152),CFG.get('spp',56),CFG.get('gpu',True),CFG.get('frames',list(range(IN+31)))
SUN_=dict(el=6.2,az=112.); sc=reset(GPU,SPP,CFG.get('thr',.022)); sky(SUN_['el'],SUN_['az'],strength=.40,sun=8.5,col=(1.,.60,.34),cseed=11.4,ccol=(1.5,1.02,.92),cloud=1.)
D=24.; ground(rows=int(H*1.35),cols=int(W*1.2),spread=.95,extra=prints([(-1.3,1.0),(-2.1,4.2),(-2.6,8.),(-1.9,13.5)],seed=8)).pass_index=1; s_=.14 if CFG.get('coarse') else .045; X_,Y_=np.meshgrid(np.arange(-33.,-.5,s_),np.arange(1.0,27.,s_)); Z_=land(X_,Y_); Z_=prints([(-1.3,1.0),(-2.1,4.2),(-2.6,8.),(-1.9,13.5)],seed=8)(X_,Y_,Z_)-.012*ss(.95,.80,-X_/(Y_+1.2))-.004; o=obj('sand5',mesh('sand5',np.stack([X_,Y_,Z_],-1).reshape(-1,3),grid=X_.shape),bpy.data.materials['sand']); o.pass_index=1; water(); surf(); debris(); headland(-1); headland(1,1500.,9); far_figures(); people([('manA',-15.2,47.,-.035,12.),('manB',-14.1,47.5,-.035,-8.),('dog',-16.2,46.6,-.02,-60.)]); gull(((13.5,60,16.5,1.),(15.2,63,17.9,.95),(11.,70,18.6,.9),(-17.,95,23.5,1.))); log('place')
S=Balance(D,rows=1,text=(('Ready to end',-12.75,0),('the chase?',3.2,0)),E=1.80,rails=((-12.7,-3.1),(3.25,11.3)))
nw=block('near',-14.4,11.5,6.2,141.,y=2.35,t=.8)
def tilt(X): return math.radians(-9.)*math.copysign(float(ss(0,1,min(1,abs(X)*1.05))),X) if X else 0.
cam=camera((0,0,1.15),lens=36*.97/(2*.60),focus=D,fstop=4.,horizon=.655,W=W,H=H); log('scene')
def pose(k):
    X=(k-IN-14)/16. if k>=IN else 0.; th=tilt(X); S.tip(th); S.roll(X*11.8,th); q=min(k,IN); u=1-float(ss(0.,1.,q/IN)**.9); cam.location=(-14.6*u,0,1.15+.497*u); nw.hide_render=k>=IN; return dict(X=X,th=th,sun=[SUN_['el'],SUN_['az']],ev=-.95)
film(CFG.get('name','final'),FR,pose,W,H,CFG.get('budget',520.))

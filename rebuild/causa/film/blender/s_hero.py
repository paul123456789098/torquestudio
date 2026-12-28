# shot 0. The balance: every place the disc can take on the beam, so that a hand can move it
exec(compile(open(os.path.expanduser('~/claude-blend/assets/re_causa/film/lib.py')).read(),'lib','exec')) if 'Mt' not in globals() else None
exec(compile(open(AS+'world.py').read().replace('from lib import *',''),'world','exec'))
W,H,SPP,GPU,FR=CFG.get('w',2112),CFG.get('h',1152),CFG.get('spp',56),CFG.get('gpu',True),CFG.get('frames',[14,30,22,6]+[k for k in range(31) if k not in(14,30,22,6)])
sc=reset(GPU,SPP,CFG.get('thr',.022)); sky(SUN['el'],SUN['az'])
D=24.; ground(rows=int(H*1.35),cols=int(W*1.1),extra=prints([(1.1,1.0),(1.9,4.2),(2.2,8.),(1.2,13.5)])).pass_index=1; water().pass_index=2; surf(); debris(); headland(-1); headland(1,1500.,9); far_figures(); people(PEOPLE); gull(((-15.5,60,17.5,1.),(-13.2,63,18.6,.95),(-18.5,70,19.3,.9),(16.,95,24.5,1.))); log('place')
S=Balance(D)
def tilt(X): return math.radians(-9.)*math.copysign(float(ss(0,1,min(1,abs(X)*1.05))),X) if X else 0.
def balance(X): th=tilt(X); S.tip(th); S.roll(X*11.8,th); return dict(X=X,th=th)
camera((0,0,1.15),lens=36*.97/(2*.60),focus=D,fstop=4.,horizon=.655,W=W,H=H); log('scene')
film(CFG.get('name','hero'),FR,lambda k:balance((k-14)/16.),W,H,CFG.get('budget',520.))

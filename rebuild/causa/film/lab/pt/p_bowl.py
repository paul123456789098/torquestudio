# shot 4. The cradle: every place the disc can take while two sides talk
exec(compile(open(os.path.expanduser('~/claude-blend/assets/re_causa/film/lib.py')).read(),'lib','exec')) if 'Mt' not in globals() else None
exec(compile(open(AS+'world.py').read().replace('from lib import *',''),'world','exec')); exec(compile(open(AS+'journey.py').read(),'journey','exec')); exec(compile(open(AS+'pj.py').read(),'pj','exec'))
SPP,GPU,FR=CFG.get('spp',36),CFG.get('gpu',True),CFG.get('frames',list(range(38)))
sc=reset(GPU,SPP,CFG.get('thr',.022)); sky(SUN['el'],SUN['az'],cseed=3.1)
bowl_ground_p(CFG.get('coarse')); ink=concrete('ink','#2a2825','#57534c','#141312',5.,k=.5,wear=.35,pores=.5,rough=.7); S=bowl_set_p(ink); log('place')
HO=.55; cam=pcam(BC,focus=35.,fstop=5.6,horizon=HO); log('scene')
IN=9 # first the sky, then the camera comes down to where the talk goes on
def pose(k):
    q=max(0,k-IN); phi=math.radians((q-14)*4.3) if k>=IN else math.radians(60.2); swing(S,phi); e=1-float(ss(0,IN,min(k,IN))**1.15); p=math.radians(66.)*e; cam.rotation_euler=(math.pi/2+p,0,0); cam.data.shift_y=(HO-.5)*H/W*(1-float(ss(0.,.35,e))); return dict(phi=phi,inn=float(k<IN))
film(CFG.get('name','pt_bowl'),FR,pose,W,H,CFG.get('budget',520.))

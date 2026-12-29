# tall 0. The balance, close; the words stand behind it on a scaffold
exec(compile(open(os.path.expanduser('~/claude-blend/assets/re_causa/film/lib.py')).read(),'lib','exec')) if 'Mt' not in globals() else None
exec(compile(open(AS+'world.py').read().replace('from lib import *',''),'world','exec')); exec(compile(open(AS+'pj.py').read(),'pj','exec'))
SPP,GPU,FR=CFG.get('spp',40),CFG.get('gpu',True),CFG.get('frames',list(range(0,31,2))); NIGHT=False
sc=reset(GPU,SPP,CFG.get('thr',.028)); sky(SUN['el'],SUN['az'])
D=24.; Y0=3.4; c_=CFG.get('coarse'); [setattr(o,'pass_index',1) for o in corridor(-8.5,14.5,5.2,31.,.07 if c_ else .022,extra=prints([(1.1,6.4),(1.9,9.6),(2.2,13.4),(1.2,18.)]))]; water().pass_index=2; surf(); debris(); headland(-1); headland(1,1500.,9); far_figures(); people([('manA',4.6,41.,-.035,14.),('manB',5.7,41.5,-.035,-8.),('dog',3.6,40.6,-.02,-60.),('manC',-7.2,52.,-.035,30.)]); gull(((-4.5,60,34.,1.),(-2.6,63,35.6,.95),(7.,70,31.5,.9))); log('place')
S=Balance(D,rows=1,text=(),rails=((-60.,-59.),)); S.rods.hide_render=True; ink=concrete('ink','#2a2825','#57534c','#141312',5.,k=.5,wear=.35,pores=.5,rough=.7); mast(('Stop managing','your invoices,','start controlling','your cash.'),-6.35,30.5,CFG.get('ztop',20.1),CFG.get('E',1.86),ink,dp=.06)
def tilt(X): return math.radians(-9.)*math.copysign(float(ss(0,1,min(1,abs(X)*1.05))),X) if X else 0.
cam=pcam((0,Y0,1.15),focus=D-Y0); log('scene')
def pose(k):
    X=(k-14)/16.; th=tilt(X); S.tip(th); S.roll(X*11.8,th); u=math.copysign(float(ss(.12,1.,abs(X))),X)*5.2; cam.location=(u,Y0,1.15)
    for i,x in enumerate((4.6,5.7,3.6)): bpy.data.objects['p%d'%i].location.x=x-1.35*(1-float(ss(.1,1.,X))) # while the beam is level the stone hides them; they come out as the disc goes
    return dict(X=X,th=th)
film(CFG.get('name','pt_hero'),FR,pose,W,H,CFG.get('budget',520.))

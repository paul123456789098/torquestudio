from bowl import *
P=dict(W=1512,H=827,spp=32,pct=50,out='/home/claude/work/film/out/a',view=((-31,53.4,4.4),(6,57.2,4.0),28,2.0,7),sunaz=8,sunel=6.5,sunk=5.0,skyk=.16,rows=(0,ROWS),flip=1.0,ev=0,south=True,towers=True,exr=True,seed=5,groups=False)
for a in sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []:
    k,v=a.split('=',1); P[k]=v if isinstance(P[k],str) else eval(v)
s=reset(); K=kit.build(s); B=Bowl(s,K,rows=P['rows'],south=P['south'],west=False,flip=P['flip']); ground(s,K); goal(s,K,1)
if P['towers']: [tower(s,K,x,y) for x,y in((92,92),(92,-92),(-20,-118))]
az=math.radians(P['sunaz']); el=math.radians(P['sunel']); SD=-np.array([math.cos(az)*math.cos(el),math.sin(az)*math.cos(el),math.sin(el)])
w,sk,bg=sky(P['sunel'],0,P['skyk'],False,1.15,2.2,1.6); sk.sun_rotation=math.atan2(-SD[0],-SD[1]); sun(SD,P['sunk'],(1.0,.46,.225),.6)
loc,look,lens,fst,foc=P['view']; camera(loc,look,lens,36,foc or (Vector(look)-Vector(loc)).length,fst)
setup(P['W'],P['H'],P['spp'],P['out'],P['pct'],P['exr'],bounces=6)
if P.get('groups'):
    [setattr(o,'lightgroup','sun') for o in s.objects if o.type=='LIGHT']; s.world.lightgroup='sky'; groups(('sun','sky'),P['out'])
print('seats',B.n,'objects',len(s.objects),flush=True); render()

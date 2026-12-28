from bowl import *; import seattext
P=dict(W=1512,H=827,spp=32,pct=50,out='/home/claude/work/film/out/b',view=((-18,2,25),(6,70,13.5),37,4,0),sunaz=-20,sunel=11,sunk=5.0,skyk=.16,rows=(0,ROWS),text='99.9%',size=60,asp=1.15,towers=True,exr=True,groups=False,mode='text')
for a in sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []:
    k,v=a.split('=',1); P[k]=v if isinstance(P[k],str) else eval(v)
s=reset(); K=kit.build(s); T=seattext.grid(P['text'],146,ROWS,P['size'],asp=P['asp']) if P['mode']=='text' else None
def flip(ids,Q):
    f=np.ones(len(ids))
    if P['mode'] in('0','1'): return f*float(P['mode'])
    m=ids[:,0]==0; c=ids[m,2]+73; ok=(c>=0)&(c<146); v=np.zeros(m.sum()); v[ok]=T[ids[m,1][ok],c[ok]]; f[m]=np.where(v>.5,0,1); return f
B=Bowl(s,K,rows=P['rows'],south=False,west=False,flip=flip); ground(s,K); goal(s,K,1)
if P['towers']: [tower(s,K,x,y) for x,y in((92,92),(-70,112))]
az=math.radians(P['sunaz']); el=math.radians(P['sunel']); SD=-np.array([math.cos(az)*math.cos(el),math.sin(az)*math.cos(el),math.sin(el)])
w,sk,bg=sky(P['sunel'],0,P['skyk'],False,1.15,2.2,1.6); sk.sun_rotation=math.atan2(-SD[0],-SD[1]); sun(SD,P['sunk'],(1.0,.46,.225),.6)
loc,look,lens,fst,foc=P['view']; camera(loc,look,lens,36,foc or (Vector(look)-Vector(loc)).length,fst)
setup(P['W'],P['H'],P['spp'],P['out'],P['pct'],P['exr'],bounces=6)
if P.get('groups'):
    [setattr(o,'lightgroup','sun') for o in s.objects if o.type=='LIGHT']; s.world.lightgroup='sky'; groups(('sun','sky'),P['out'])
print('seats',B.n,'objects',len(s.objects),flush=True); render()

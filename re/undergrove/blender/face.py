# cut face of a chicory root, 42 mm square, disc of radius 20 mm
import sys,os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from patch import *
RES=int(os.environ.get('RES','1536')); SPP=int(os.environ.get('SPP','128')); ONLY=os.environ.get('ONLY','alb,nrm,hgt,sky').split(',')
sc=reset(); raw(sc); p=Patch(42.0,42.0,.035,11); rng=p.rng
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
X=p.xx-.5; Y=p.yy+.35; th=np.arctan2(Y,X); r=np.hypot(X,Y)/20.0; wob=.115*p.fbm(24,24,2,1)+.042*p.fbm(7,7,3,2)+.012*p.fbm(1.8,1.8,2,3); q=r+wob
TW=.16*p.fbm(15,15,2,61)*np.clip(r*1.4,0,1)+.035*p.fbm(3.2,3.2,2,62)
def polar(kt,kr,oct,seed,gain=.55,ridged=False,tw=0):
    a=th+tw+TW; c=np.stack([np.cos(a)*kt/6.283,np.sin(a)*kt/6.283,q*kr],-1).reshape(-1,3); return fbm3(c,1,oct,gain,2.03,seed,ridged).reshape(p.ny,p.nx)
rays=polar(64,1.6,3,5,.6); rays2=polar(190,2.4,3,6,.55); fine=polar(520,5,2,7,.5)
xy=sm(.525,.485,q); core=sm(.10,.03,q); cork=sm(.958,.978,r+.012*p.fbm(5,5,2,3)); ph=(1-xy)*(1-cork)
star=sm(-.05,.28,rays)*sm(.03,.12,q); star2=sm(-.05,.30,rays2)
rings=.5+.5*np.sin((q+.020*rays2+.03*p.fbm(5,5,2,72))*20*2*np.pi/(1.2)); ringm=ph*sm(.60,.66,q)
cream=np.array([.70,.62,.455]); wood=np.array([.56,.435,.235]); wet=np.array([.52,.43,.275]); pith=np.array([.50,.385,.205]); lat=np.array([.78,.725,.585]); corkc=np.array([.21,.125,.060])
c=np.empty((p.ny,p.nx,3)); c[:]=cream
c=c+(wood-c)*(xy*(.25+.62*star))[...,None]; c=c+(pith-c)*(core*.75)[...,None]
c=c+(wet-c)*(ph*(.20+.34*star2*(1-.5*rings)))[...,None]; c=c+(lat-c)*(ringm*.42*rings**2*sm(-.1,.3,polar(150,9,3,12,.6)))[...,None]
cam_=np.exp(-((q-.51)/.013)**2); c=c+(np.array([.50,.405,.235])-c)*(cam_*(.30+.45*sm(-.2,.3,p.fbm(4,4,2,71))))[...,None]
ox=sm(.86,.97,q)*.42+sm(-.1,.5,p.fbm(9,9,4,20))*.10; c=c+(np.array([.50,.355,.19])-c)*ox[...,None]; c=c+(corkc-c)*cork[...,None]; c*=(1+.05*fine+.04*rays2+.07*p.fbm(.45,.45,3,21)+.09*p.fbm(2.5,2.5,3,24))[...,None]
kn=p.fbm(30,.16,3,30,.6)   # knife marks
H=.055*star*xy+.030*star2*ph-.05*cam_+.028*rings*ringm+.012*fine+.012*kn*sm(-.3,.4,p.fbm(14,14,2,31))-.10*core+.05*p.fbm(8,8,2,32)-.55*sm(.985,1.03,q)
H0=H.copy(); p.H=H.copy(); hi_=RES>900
cb=p.coll([(v*np.array([1,1,.72]),f) for v,f in p.variants(6,5 if hi_ else 4,'pebble',900)],'bead'); cd=p.coll([(ico(3)[0]*np.array([1,1,.6]),ico(3)[1])],'mist')
milk=[(.90,.885,.82),(.86,.845,.77),(.93,.92,.87)]
band=np.exp(-((q-.535)/.030)**2)*.95+np.exp(-((q-.70)/.012)**2)*.55+np.exp(-((q-.79)/.012)**2)*.40+np.exp(-((q-.87)/.012)**2)*.22+np.exp(-((q-.05)/.06)**2)*.15; band=np.clip(band*sm(-.35,.35,polar(16,2,3,40))*1.2,0,1)
p.place(cb,3000,.10,.85,2.1,(-.30,-.05),milk,.02,where=band*.6,flat=.72)
p.place(cd,14000,.018,.085,2.2,(-.3,.1),milk,.02,update=False,where=np.clip(band*.8+.05,0,1)*(q<.95))
p.build(H0,np.clip(c,.01,1).astype(np.float32),mb_noise=(4,.96,1.04),over=1.0)
p.passes('face',RES,SPP,ONLY); log('done')

# chicory taproot skin, unrolled: x around (periodic), y along the root
import sys,os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from patch import *
RES=int(os.environ.get('RES','3686')); SPP=int(os.environ.get('SPP','96')); ONLY=os.environ.get('ONLY','alb,nrm,hgt,sky').split(',')
sc=reset(); raw(sc); p=Patch(100.0,120.0,.10,7); rng=p.rng
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def blur(a,r):
    fy=np.fft.fftfreq(p.ny,p.csy)[:,None]; fx=np.fft.rfftfreq(p.nx,p.csx)[None,:]; return np.fft.irfft2(np.fft.rfft2(a)*np.exp(-2*(np.pi*r)**2*(fx**2+fy**2)),s=a.shape)
wy=2.6*p.fbm(17,15,3,101)+.9*p.fbm(5,5,3,102)+.22*p.fbm(1.6,1.6,3,103); wx=2.0*p.fbm(12,14,3,104)
n1=p.fbm(11,3.3,2,3,.45,wx=wx,wy=wy); n2=p.fbm(7,1.45,2,4,.45,wx=wx,wy=wy); n3=p.fbm(3.2,.62,2,5,.5,wx=wx*.6,wy=wy*.8)
m1=sm(-.36,.36,p.fbm(24,21,3,8)); m2=sm(-.3,.4,p.fbm(13,15,3,9)); m3=sm(-.2,.5,p.fbm(9,11,3,10))
cr=lambda n,w:np.exp(-(n/w)**2)
c1=cr(n1,.030)*m1; c2=cr(n2,.036)*m2; c3=cr(n3,.05)*m3
bul=(1-np.exp(-(n1/.16)**2))*m1*.42+(1-np.exp(-(n2/.18)**2))*m2*.20+(1-np.exp(-(n3/.2)**2))*m3*.07
lon=p.fbm(.55,9,3,6,.5,wx=.8*wy); pit=p.fbm(.42,.36,3,12,.6); pit2=p.fbm(1.3,.9,3,13,.6)
H=.62*p.fbm(13,17,3,2)+bul-.20*c1-.12*c2-.05*c3+.030*lon+.030*pit+.05*pit2
flakes=sm(.18,.30,p.fbm(2.2,1.1,4,14,.6,wx=wx,wy=wy))*sm(-.1,.4,p.fbm(12,12,3,15)); H+=.045*flakes
light=np.zeros_like(H)
for i in range(260):   # lenticels: short pale dashes across the root
    x=rng.uniform(-50,50); y=rng.uniform(-60,60); a=rng.uniform(.35,1.5); b=rng.uniform(.07,.15); dx=((p.xx-x+50)%100)-50; dy=((p.yy-y+60)%120)-60; m=(np.abs(dx)<a*2.2)&(np.abs(dy)<b*4+.5); q=dy[m]+.12*np.sin(dx[m]*1.7+i); e=np.exp(-((dx[m]/a)**2+(q/b)**2)); H[m]+=.07*e; light[m]=np.maximum(light[m],e)
stain=sm(-.4,.5,p.fbm(15,11,4,21,.6)); warm=p.fbm(6,5,4,22,.6); fil=sm(-.03,.32,p.fbm(12,9,5,31,.62)+.30*c1+.24*c2-.3*(bul-.3)); film=fil*(.55+.45*sm(-.2,.3,p.fbm(.8,.6,3,33,.6)))
tan=np.array([.44,.315,.185]); pale=np.array([.56,.43,.285]); brown=np.array([.27,.165,.082]); soil=np.array([.095,.055,.029])
c=brown+(tan-brown)*stain[...,None]; c=c+(pale-c)*(sm(.18,.62,bul)*.55)[...,None]; c*=(1+.10*warm)[...,None]*np.array([1,1-.0,1]); c=c*(1-.16*sm(-.1,.35,pit)[...,None]*1)
cre=np.clip(.75*c1+.55*c2+.32*c3,0,1)[...,None]; c=c*(1-cre)+np.array([.105,.058,.028])*cre; c=c*(1-.5*light[...,None])+np.array([.60,.47,.31])*.5*light[...,None]; c=c*(1-.18*flakes[...,None])+np.array([.60,.49,.34])*.18*flakes[...,None]
c=c*(1-film[...,None]*.80)+soil*film[...,None]*.80
H+=.05*film*(1+p.fbm(.5,.5,3,35)); H0=H.copy(); p.H=H.copy()
hum=[(.050,.030,.017),(.040,.024,.014),(.062,.038,.021),(.034,.021,.013),(.075,.045,.025)]; clay=[(.105,.060,.031),(.085,.047,.024),(.13,.078,.042)]; quartz=[(.26,.21,.155),(.18,.14,.095),(.36,.31,.24)]
hi_=RES>1500
cm=p.coll(p.variants(14,4 if hi_ else 3,'clod',160),'cl'); cg=p.coll(p.variants(16,2,'grain',500),'gr')
dirt=np.clip(fil*1.0+.35*c1+.02,0,1)
p.place(cm,150,.35,1.15,2.6,(-.35,.1),hum+clay,.12,cavity=1,where=fil)
p.place(cm,9000,.10,.36,2.4,(-.35,.35),hum*2+clay,.15,cavity=2,where=dirt)
p.place(cg,130000,.03,.12,2.1,(-.35,.5),hum*5+clay*4+quartz,.2,cavity=2,update=False,where=dirt)
p.crawl(190,(3,16),[.025,.045,.075],[.5,.36,.14],[(.42,.31,.18),(.50,.39,.24),(.28,.18,.10)],ang=-np.pi/2,spread=1.1,turn=.14,lift=(-.2,1.2),sink=.1)
np.save(O+'/skin_H0.npy',H0.astype(np.float32))
p.build(H0,np.clip(c,.01,1).astype(np.float32),mb_noise=(3.1,.88,1.13),over=1.15)
p.passes('skin',RES,SPP,ONLY); log('done')

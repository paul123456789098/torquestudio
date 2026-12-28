# SET 6. The same clearing after sunset. Where the can stood there is a plant
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else os.path.expanduser('~/claude-blend/assets/re_undergrove/film'))
import field as F0
from parts import *
def build(q=1.,dew=1.):
    F0.FOG=np.array([.030,.046,.074]); F0.WARM=(.95,.42,.20); F0.SUN=np.array([math.sin(-.22)*math.cos(.035),math.sin(.035),-math.cos(-.22)*math.cos(.035)]); F0.FOGD=8200.; os.environ.update(H1='.25',H2='.11',H3='.050',SUNW='0.02',CARD='1.3e5',STRIP='9e4')
    f=F0.can; F0.can=lambda *a,**k:link(D.objects.new('nocan',None)); d=F0.dew_on_can; F0.dew_on_can=lambda *a,**k:[]; p=F0.plant; hold={}
    def pl(c,dew=1.): g=p(None,dew=dew); g.location=(0,0,-121.); hold['g']=g; return g
    F0.plant=pl; r=F0.build(1,0.,q,dew); F0.can,F0.dew_on_can,F0.plant=f,d,p
    s=bpy.context.scene; rr_=np.random.default_rng(4); so=m_soil('heal',.6); mid=dress(clods('hl',10,4,160),so); n=int(1500*q); a=rr_.uniform(0,6.28,n); d_=31*np.sqrt(rr_.random(n)); y=-1.+3.4*np.exp(-(d_/15)**2); sz=np.minimum(.7*(1-rr_.random(n)*.98)**(-1/2.2),4.); scatter('heal',mid,B(np.stack([d_*np.cos(a),y+sz*.1,d_*np.sin(a)],1)),sz,rquat(n,rr_),HUM[rr_.integers(0,5,n)],seed=3); X,Z=np.meshgrid(np.linspace(-31,31,60),np.linspace(-31,31,60),indexing='ij'); R=np.hypot(X,Z); Y=-1.4+3.4*np.exp(-(R/15)**2)-3*sm(27,31,R); mesh('mound',B(np.stack([X,Y,Z],-1).reshape(-1,3)),grid(60,60)[:,::-1],m_soil('healb',.6,False),attrs={'c':('FLOAT_VECTOR',np.tile(HUM[1],(3600,1)))}); area((-300,420,-500),(0,60,0),(300,200),E('MOON',1.6e6),(.50,.66,1.)); return r
if __name__=='__main__':
    sc=reset(); build(E('Q',1.),E('DEW',1.)); W=E('W',640); camera((0,40,560),(0,92,0),42,E('F',2.8),(0,70,18),W,int(round(W*9/16))); out(OUT+'/'+E('NAME','dusk_t')+'.exr',E('SPP',24),E('THR',0.),passes=('z',)); log('done')

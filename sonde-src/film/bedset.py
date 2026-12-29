# the bed of the film: human scale, the same cloth simulations as before, better cloth material
from fx import *
import rack, bed, random
def mats():
    def fabric(name,col,scale=1.,crease=.6,sss=.0,sheen=.25):
        m,g,o=new(name); c=g('ShaderNodeTexCoord',out=3); s=tex(g,'smudge',c,900); n=g('ShaderNodeTexNoise',{'Vector':c,'Scale':3.2,'Detail':8.,'Roughness':.62,'Distortion':.4}); n2=g('ShaderNodeTexNoise',{'Vector':g('ShaderNodeMapping',{'Vector':c,'Scale':(1.,.35,1.)}),'Scale':7.,'Detail':6.,'Roughness':.6})
        # weave: only matters close up, below a pixel it averages out to roughness
        wx=g('ShaderNodeTexWave',{'Vector':c,'Scale':22*scale,'Distortion':1.2,'Detail':2.,'Detail Scale':3.},wave_type='BANDS',bands_direction='X'); wy=g('ShaderNodeTexWave',{'Vector':c,'Scale':22*scale,'Distortion':1.2,'Detail':2.,'Detail Scale':3.},wave_type='BANDS',bands_direction='Y')
        cr=g.m('ABSOLUTE',g.m('SUBTRACT',(n,0),.5)); cr=g.ramp(cr,.0,.09,1.,0.); h=g.m('ADD',g.m('MULTIPLY',cr,crease),g.m('ADD',g.m('MULTIPLY',(n2,0),.8),g.m('MULTIPLY',g.m('ADD',(wx,1),(wy,1)),.05)))
        b=g('ShaderNodeBump',{'Height':h,'Strength':.55,'Distance':.055}); cc=g.mix(g.ramp(s,.2,.8),tuple(x*.90 for x in col),col)
        p=g('ShaderNodeBsdfPrincipled',{'Base Color':cc,'Roughness':.86,'Sheen Weight':sheen,'Sheen Roughness':.45,'Specular IOR Level':.22,'Normal':b,'Subsurface Weight':sss,'Subsurface Radius':(.10,.09,.075),'Subsurface Scale':.25}); g.put(o,'Surface',p)
    fabric('sheet',(.74,.72,.68)); fabric('duvet',(.76,.74,.70),sss=.18); fabric('pillow',(.78,.76,.72),sss=.18); fabric('sock',(.20,.21,.22),2.,.2); fabric('sockaccent',(.62,.10,.03),2.,.2); fabric('rug',(.33,.31,.28),.6,.4)
    wood('oak',(.105,.052,.022),(.235,.128,.058)); wood('oakz',(.105,.052,.022),(.235,.128,.058),axis='Z'); wood('oakt',(.095,.047,.020),(.215,.115,.050),.36,axis='Y'); picture('screen','phone.png',.55); surf('blackp',(.02,.02,.02),.5); surf('brass',(.70,.46,.20),.26,1,smudge=.14,scr=.4,finger=.2); surf('slipper',(.13,.135,.14),.9,dust=.4)
    surf('phone',(.012,.013,.015),.08,smudge=.05,finger=.4,scr=.2); surf('phoneback',(.12,.125,.135),.30,smudge=.05,finger=.3); surf('mug',(.70,.68,.63),.2); surf('page',(.70,.67,.58),.9); surf('book1',(.05,.09,.14),.6); surf('book2',(.42,.08,.03),.6); surf('book3',(.55,.50,.38),.6)
    # hair: dark brown strands
    m,g,o=new('hair'); h=g('ShaderNodeBsdfHairPrincipled',parametrization='MELANIN');
    for k,v in dict([('Melanin',.86),('Melanin Redness',.6),('Roughness',.28),('Radial Roughness',.35),('Random Color',.25),('Random Roughness',.2)]).items():
        q=[i for i in h.inputs if i.name==k]
        if q: q[0].default_value=v 
    r=g('ShaderNodeObjectInfo',out=5); g.put(o,'Surface',h)
    m,g,o=new('opal'); p=g('ShaderNodeBsdfPrincipled',{'Base Color':(.85,.80,.70,1),'Roughness':.28,'Emission Color':(1.,.50,.175,1),'Emission Strength':14.}); g.put(o,'Surface',p); LAMPN['m']=p
LAMPN={}
def setup(K=10.):
    r=K/bed.K; bed.K=K; bed.BX=tuple(a*r for a in bed.BX); bed.BY=tuple(a*r for a in bed.BY); bed.RW*=r; bed.RD*=r; bed.RH*=r; bed.RY*=r; bed.RZ*=r
def make(morning=False,sim=None,near=False):
    """returns a collection; origin = middle of the bed on the floor; head to -X in the module, turned by the caller"""
    setup(); sim=sim or BL+'/sim/'; X,Y=bed.bed_xy(0,0); K=bed.K; Z=bed.RZ
    G=Group('bedbody'); 
    # low steel and oak frame on legs, so that light runs under the bed
    for sx in(-1,1): G.add(bed.hbox(5,132,12,X/K+sx*101,Y/K,Z/K+16,.5,3),'oak')
    for sy in(-1,1): G.add(bed.hbox(200,3.2,12,X/K,Y/K+sy*64.4,Z/K+16,.5,3),'oak')
    G.add(bed.hbox(198,126,2,X/K,Y/K,Z/K+20,.2,1),'blackp')
    for sx in(-1,1):
        for sy in(-1,1): G.add(bed.hbox(6,6,17,X/K+sx*98,Y/K+sy*61,Z/K,.4,3),'oak')
    # headboard: two rails and slats
    G.add(bed.hbox(4,132,8,X/K-103,Y/K,Z/K+92,.8,3),'oakt'); 
    for sy in(-1,1): G.add(bed.hbox(5,6,92,X/K-103,Y/K+sy*62,Z/K+4,.6,3),'oakz')
    for k in range(9): G.add(bed.hbox(1.8,5,66,X/K-103,Y/K-52+k*13,Z/K+27,.4,2),'oakz')
    bm=bed.hbox(200,124,16,X/K,Y/K,Z/K+22,6,6); G.add(bm,'sheet'); body=G.build()
    G=Group('bedding'); bed.bedding(G,sim,morning); bd=G.build(angle=180)
    hr=[] if morning else [hair(k=1.6)]
    c=move([body,bd]+hr,coll('bedc'))
    for o in c.objects: o.location=(-X*U,-Y*U,-Z*U)
    for o in hr: o.location=(0,0,0)
    # nightstand with the lamp, a phone and a book; on the head end, both far and near sides possible
    G=Group('stand'); S=lathe([(0,0),(17*K,0),(17.4*K,.4*K),(17.4*K,.0*K)],64,'Z',(0,0,0),False)
    G.add(lathe([(0,45*K),(19*K,45*K),(19.6*K,45.6*K),(19.6*K,47.2*K),(19.45*K,47.65*K),(19.2*K,47.8*K),(0,47.8*K)],96,'Z',(0,0,0),caps=False),'oakt'); G.add(lathe([(0,18*K),(16*K,18*K),(16*K,19.6*K),(0,19.6*K)],64,'Z',(0,0,0),caps=False),'oak')
    for k in range(3): a=2.094*k+.4; G.add(tube([(math.cos(a)*12*K,math.sin(a)*12*K,46*K),(math.cos(a)*18*K,math.sin(a)*18*K,0)],1.4*K,16),'oak')
    lz=47.8*K; lx,ly=(-59,-27) if near else (-5*K,4*K); G.add(lathe([(0,0),(6*K,0),(6.2*K,.3*K),(6.2*K,1.1*K),(5.6*K,1.5*K),(1.0*K,1.7*K),(.62*K,2.4*K),(.62*K,15*K),(3.2*K,15.4*K),(3.6*K,16.2*K),(3.6*K,17*K)],56,'Z',(lx,ly,lz),caps=False),'brass')
    G.add(tube([(lx-6*K,ly,lz+.8*K),(lx-9*K,ly+1*K,lz+.5*K),(lx-13*K,ly+3*K,lz-.6*K),(lx-15.2*K,ly+4*K,lz-6*K),(lx-15*K,ly+5*K,lz-30*K),(lx-17*K,ly+9*K,.6*K),(lx-60*K,ly+30*K,.5*K),(lx-130*K,ly+10*K,.5*K)],.33*K,10),'cblack')
    M=tr(39,52,lz)@rot(158,'Z') if near else tr(4.6*K,-7.4*K,lz)@rot(-17,'Z'); G.add(plate([rr(75,156,12.5,0,0,14)],8.0,1.7,5,'XY',(0,0,4.2)),'phoneback',M); G.add(plate([rr(72.4,153.4,11.4,0,0,14)],.9,.4,3,'XY',(0,0,8.35)),'phone',M); scr=(M,69.2,149.6)
    G.add(lathe([(0,.5*K),(3.0*K,.5*K),(3.2*K,.2*K),(3.5*K,.4*K),(3.9*K,11*K),(3.75*K,11.05*K),(3.35*K,.9*K),(0,.8*K)],64,'Z',(58,-66,lz) if near else (5*K,8.5*K,lz),caps=False),'glass')
    st=G.build(angle=40); r=7.6*K; G=Group('globe'); G.add(lathe([(r*math.sin(t),-r*math.cos(t)) for t in [math.pi*i/40 for i in range(41)]],64,'Z',(lx,ly,lz+16.4*K+r),caps=False),'opal'); gl=G.build(angle=180); sc=rcard(scr[1],scr[2],9.8,'screen',name='screen'); sc.matrix_world=scr[0]@Matrix.Translation((0,0,8.84*U)); sc.pass_index=11; c2=move([st,gl,sc],coll('standc'))
    return c,c2,(lx,ly,lz+16.4*K+r,r)

def hair(seed=3,n=9000,k=1.):
    """the back of a sleeping head: strands grow from the scalp, part at the crown, lie on the pillow. Module metres -> BU"""
    import numpy as np
    r=np.random.default_rng(seed); c=np.array([-.60,.02,.345+.185]); R=np.array([.125,.098,.108]); P=[]; W=[]
    cl=r.normal(size=(70,3)); cl/=np.linalg.norm(cl,axis=1)[:,None]; cw=r.normal(0,1,(70,3))*.045
    m=10; i=0
    while len(P)<n:
        d=r.normal(size=3); d/=np.linalg.norm(d)
        if d[1]<-.45 and d[2]<.55: continue                      # the face looks to -y
        if d[2]<-.75: continue
        q=c+d*R; q0=q.copy(); j=int(np.argmax(cl@d)); L=(.10+.13*r.random())*(1.1 if d[2]>.2 else .8); cr=np.array([.25,.55,.80]); f=d-cr*(d@cr); f/=np.linalg.norm(f)+1e-6; f=f+np.array([.35,.25,-.25]); pts=[q0.copy()]; v=d*.55+f*.6; st=L/(m-1); wob=r.normal(0,.10,3)+cw[j]*3
        for t in range(1,m):
            a=t/(m-1); g=np.array([0,0,-1.])*(.25+.9*a); v=v*.72+(f*.5+g*.55+wob*.5+cw[j]*2.2*a)*.28*1.4; v/=np.linalg.norm(v); q=q+v*st; e=(q-c)/(R*1.015); l=np.linalg.norm(e)
            if l<1: q=c+e/l*R*1.015
            zf=.345+.115+.02*np.sin(q[0]*40)                      # the pillow under the head
            if q[2]<zf-.03: q[2]=zf-.03+(q[2]-zf+.03)*.1
            pts.append(q.copy())
        P.append(pts); W.append(.6+.7*r.random())
    P=np.array(P,np.float32)*10.; h=D.hair_curves.new('hair'); h.add_curves([m]*n); h.attributes['position'].data.foreach_set('vector',P.reshape(-1)); a=h.attributes.get('radius') or h.attributes.new('radius','FLOAT','POINT'); t=np.linspace(0,1,m); a.data.foreach_set('value',(np.outer(np.array(W),1-.72*t**2)*.00085*k).astype(np.float32).reshape(-1)); h.materials.append(MATS['hair']); o=link(D.objects.new('hairo',h)); return o

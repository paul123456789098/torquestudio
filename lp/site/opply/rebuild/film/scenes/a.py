# shot A: the night shelf
from fl import *
PH=math.radians(float(os.environ.get('PHD','66'))); E1=V3((-math.cos(PH),math.sin(PH),0)); IN=V3((math.sin(PH),math.cos(PH),0)); V0=.55
def W(u,v,z=0): return E1*u+IN*(v-V0)+V3((0,0,z))
RZ=math.pi-PH   # local x runs along the shelf to the left and back
def shelf_set(far=70,lights=True):
    S={}; st=f_steel(); al=f_alu(); dk,_=mat('dk',(.006,.005,.010,1),.7)
    root=empty((0,0,0),0,name='shelf'); 
    def bx(name,u0,u1,v0,v1,z0,z1,m,bev=.012):
        o=rbox(name,(u1-u0,v1-v0,z1-z0),bev,m); c=W((u0+u1)/2,(v0+v1)/2,(z0+z1)/2); o.location=c; o.rotation_euler.z=math.atan2(E1.y,E1.x); return o
    H=3.25
    for k,z in enumerate((-H,0,H)):
        bx('board',-14,far,0,4.1,z-.05,z,st); bx('lip',-14,far,-.02,.03,z-.36,z,st)
        r=bx('rail',-14,far,-.075,-.035,z-.36,z+.006,al,.006); bx('railt',-14,far,-.10,-.03,z-.012,z+.010,al,.006); bx('railb',-14,far,-.10,-.03,z-.372,z-.350,al,.006)
    for i in range(-1,8): bx('post',i*10-.12+3,i*10+.12+3,3.9,4.02,-6,8,st,.01)
    S['bx']=bx; S['H']=H; return S
def tag(u,w=.72,h=.29,tex=None):
    b=rbox('tag',(w,.035,h),.012,mat('tagb',(.72,.72,.76,1),.38)[0]); c=W(u,-.115,-.175); b.location=c; b.rotation_euler=(math.radians(-6),0,math.atan2(-E1.y,-E1.x)); return b
def goods_on(S,M,far=70):
    J,M=f_jar(128,M=M); parts=sum(J.values(),[]); c=coll_of(parts,'jar'); R=random.Random(5); n=0
    for k in range(-6,int(far/.95)):
        for r in range(3 if k<26 else 1):
            if k==0 and r==0: continue
            if k<-1 and r==0 and False: continue
            p=W(k*.96+(.10 if k>0 else -.10 if k<0 else 0)+R.uniform(-.015,.015),V0+.34+r*.96+R.uniform(-.02,.02)); inst_coll(c,p,PH+R.uniform(-.12,.12)*-1); n+=1
    return J,M,c
H2=3.4
def run(out,rx=480,ry=262,spp=32,gpu=False,yaw=0,**k):
    reset(); s=film(spp,rx,ry,gpu); world((.004,.003,.010),1)
    S=shelf_set(); hero,M=f_jar(256); far,_,cj=goods_on(S,M)
    # upper and lower shelf: cartons and pouches, only ever seen as soft shapes
    R=random.Random(8); cols=['#FFB938','#B79CFF','#7DA6FF','#3ADDDD','#FFB938','#7A34FF']; cm=[mat('c%d'%i,tuple(x*.8 for x in col(c)[:3])+(1,),.45)[0] for i,c in enumerate(cols)]
    u=-6
    while u<66:
        w=R.uniform(.9,1.3); h=R.uniform(1.5,2.2); b=R.choice(range(6))
        for q in range(R.choice((1,2,3))): S['bx']('ct',u,u+w,.35,.9,S['H'],S['H']+h,cm[b],.02); u+=w+.05
    u=-6
    while u<66:
        w=R.uniform(.9,1.3); h=R.uniform(1.5,2.2); b=R.choice(range(6))
        for q in range(R.choice((1,2,3))): S['bx']('ct',u,u+w,.35,.9,-S['H'],-S['H']+h,cm[b],.02); u+=w+.05
    # led under each board: a visible bar and the light it gives
    for z in (S['H'],0,2*S['H']):
        S['bx']('led',-14,70,.34,.42,z-.085,z-.062,f_emit('led',(1,.95,1),26 if z>0 else 10),.004)
        if z>0:
            l=area('ledl',W(28,.38,z-.10),W(28,.9,0),(84,.08),2300,(.93,.90,1)); l.rotation_euler=(0,0,math.atan2(E1.y,E1.x)); l.rotation_euler.x=math.radians(16)
    # the next gondola, seen through the open shelf: only colour and light arrive here
    R=random.Random(21)
    for z in (-H2,0,H2,2*H2):
        S['bx']('b2',-10,70,11,13,z-.06,z,mat('b2m',(.01,.008,.02,1),.5)[0]); S['bx']('l2',-10,70,10.95,11.02,z-.02,z+.03,f_emit('l2',(.75,.55,1) if z else (.35,.85,1),7),.004); u=-8
        while u<62:
            w=R.uniform(.8,1.5); hh=R.uniform(1.2,2.3); b=R.choice(range(6))
            for q in range(R.choice((1,2,3))): S['bx']('c2',u,u+w,11.3,12,z,z+hh,cm[b],.02); u+=w+.06
        q=area('g2',W(24,10.4,z+H2-.25),W(24,11.6,z),(70,.3),420,(.9,.8,1)); q.rotation_euler=(math.radians(-25),0,math.atan2(E1.y,E1.x))
    # the other side of the aisle and the ceiling: circles of light
    R=random.Random(3)
    for i in range(46):
        d=R.uniform(18,60); p=W(R.uniform(10,80),-R.uniform(13,16),R.choice((-2.6,.6,3.8,6.6))+R.uniform(-.1,.1)); bpy.ops.mesh.primitive_uv_sphere_add(radius=R.uniform(.05,.12),location=p,segments=12,ring_count=8); bpy.context.object.data.materials.append(f_emit('b%d'%i,R.choice((VIO,TEAL,(1,.8,.9),VIO,TEAL)),R.uniform(60,240)))
    HO=sum(hero.values(),[]); only(area('rimT',(2.6,1.5,1.3),(0,0,.5),(.30,2.6),120,TEAL),HO,'a'); only(area('rimV',(-2.3,1.4,1.2),(0,0,.5),(.30,2.4),110,VIO),HO,'b'); only(area('key',(-3.2,-3.6,3.0),(0,0,.55),(.9,.6),62,WHITE),HO,'c'); only(area('fill',(2.4,-6,.6),(0,0,.5),(2,2),10,(.6,.55,1)),HO,'d')
    tg=tag(0); cd=10.1; h=.42; c=camera((0,-cd,h),(0,0,h),100); a=math.radians(yaw); c.location=(math.sin(a)*cd,-math.cos(a)*cd,h); c.rotation_euler=(math.pi/2,0,a); lens(c,100,1.25,cd-.40,shift=(-.215,.040)); c.data.lens=108
    exr(s) if out.endswith('.exr') else None; render(out)
if __name__=='__main__' and not os.environ.get('FJOB'):
    a=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else sys.argv[1:]; run(a[0],*(int(x) for x in a[1:4]))

# shots A and B: the night shelf, lights going out one after another
from fl import *; import a as A
from a import W,E1,IN,V0,PH
cl=lambda x,a=0.,b=1.:max(a,min(b,x)); ss=lambda t:(lambda q:q*q*(3-2*q))(cl(t)); s5=lambda t:(lambda q:q*q*q*(q*(q*6-15)+10))(cl(t)); L=lambda a,b,t:a+(b-a)*t
AZ=math.atan2(E1.y,E1.x); H=3.9; SEG=[(-13+7*i,-13+7*(i+1)) for i in range(11)]
class Shelf:
    def __init__(s,t):
        s.fin=t.get('fin',False); reset(); s.sc=film(t.get('spp',64),t.get('rx',1920),t.get('ry',1050),t.get('gpu',True)); q=t.get('q',1.0); s.w=world((.0035,.003,.009),1); st=f_steel((.016,.014,.026),.30,.50); al=f_steel((.030,.026,.050),.26,.36,'frail'); s.lit=[]; far=66
        def bx(name,u0,u1,v0,v1,z0,z1,m,bev=.012): o=rbox(name,(u1-u0,v1-v0,z1-z0),bev,m); o.location=W((u0+u1)/2,(v0+v1)/2,(z0+z1)/2); o.rotation_euler.z=AZ; return o
        s.bx=bx
        for z in (-H,0,H,2*H):
            bx('board',-16,far,0,4.1,z-.05,z,st); bx('lip',-16,far,-.02,.03,z-.36,z,st); bx('rail',-16,far,-.075,-.035,z-.36,z+.006,al,.006); bx('railt',-16,far,-.10,-.03,z-.012,z+.010,al,.006); bx('railb',-16,far,-.10,-.03,z-.372,z-.350,al,.006)
        for i in range(-1,7): bx('post',i*10+2.9,i*10+3.1,3.9,4.02,-8,9,st,.01)
        pn=mat('panel',(.060,.026,.190,1),.42)[0]; [bx('panel',i*2.5-15.98,i*2.5-13.52,4.06,4.10,z+.02,z+H-.40,pn,.02) for i in range(33) for z in (-H,0,H)]
        # the hero and the others
        s.jar,M=f_jar(int(256*q),print_=None); s.root=empty(name='jar'); [setattr(o,'parent',s.root) for o in sum(s.jar.values(),[])]; s.HO=sum(s.jar.values(),[]); R=random.Random(11)
        lids=[f_lid('#0D0A22'),f_lid('#E9E4F5'),f_lid('#4A17D8'),f_alu('lidm',(.16,.34))]; riv=[]
        for i in range(6):
            m,tt=mat('riv%d'%i,(1,1,1,1),.42); im=timg(tt,'riv%d.jpg'%i,True,ext='EXTEND'); hs=tt.n('ShaderNodeHueSaturation'); hs.inputs['Value'].default_value=.78; hs.inputs['Saturation'].default_value=.92; tt.l(im.outputs[0],hs.inputs['Color']); tt.l(hs.outputs[0],tt.b.inputs['Base Color']); g=glass(128); g.data.materials.append(M['glass']); lg=lugs(); lg.data.materials.append(M['glass']); a_,b_=spread(.80,False,64); lb=label(160,10); lb.data.materials.append(m); l1,l2=lid(160); l1.location.z=l2.location.z=.815
            cm=M['choc'] if i%2==0 else s.cream(i); [o.data.materials.append(cm) for o in (a_,b_)]; [o.data.materials.append(lids[(0,2,3,1,0,2)[i]]) for o in (l1,l2)]; riv.append(coll_of([g,lg,a_,b_,lb,l1,l2],'riv%d'%i))
        if s.fin:
            g=glass(144); g.data.materials.append(M['glass']); lg=lugs(); lg.data.materials.append(M['glass']); a_,b_=spread(.80,False,72); lb=ring_label(144); lb.data.materials.append(M['label']); l1,l2=lid(144); l1.location.z=l2.location.z=.815; [o.data.materials.append(M['choc']) for o in (a_,b_)]; [o.data.materials.append(M['lid']) for o in (l1,l2)]; own=coll_of([g,lg,a_,b_,lb,l1,l2],'own'); s.pos=[]
        seq=[]; 
        while len(seq)<90: k=R.choice([x for x in range(6) if not seq or x!=seq[-1]]); seq+= [k]*R.choice((1,2,2,3))
        for k in (range(-9,int(far/1.0)) if s.fin else ()):
            for z0 in (-H,0,H):
                for r in range(3 if k<26 else 1):
                    if z0==0 and k==0 and r==0: s.pos.append((0,0,0)); continue
                    p=W(k*.98+R.uniform(-.012,.012),V0+.02+r*.99+R.uniform(-.015,.015),z0); inst_coll(own,p,R.uniform(0,6.28)); 
                    if r==0 and k<34: s.pos.append((round(p.x,4),round(p.y,4),z0))
        for k in (() if s.fin else range(-7,int(far/1.0))):
            for r in range(3 if k<20 else 2 if k<40 else 1):
                if r==0 and k in (0,-1): continue
                kd={1:2,2:0,3:3,4:5,5:1}.get(k,seq[k+7]) if r==0 else seq[(k+7+31*r)%80]; sc=(.96,1.0,.98,1.03,.94,1.0)[kd]; p=W(k*1.0+(.12 if k>0 else -.16 if k<0 else 0)+R.uniform(-.02,.02),V0+.36+r*1.0+R.uniform(-.03,.03)); e=inst_coll(riv[kd],p,R.uniform(-.25,.25)-.35); e.scale=(sc,sc,sc*(.94,1.06,1.0,1.10,.92,1.02)[kd])
        cols=['#B79CFF','#E9E4F5','#17103F','#FFB938','#7DA6FF','#7A34FF']; cm=[mat('c%d'%i,tuple(x*.7 for x in col(c)[:3])+(1,),.45)[0] for i,c in enumerate(cols)]
        for z0 in (() if s.fin else (H,-H)):
            u=-6
            while u<60:
                w=R.uniform(.9,1.3); h=R.uniform(1.5,2.2); b=R.choice(range(6))
                for q_ in range(R.choice((1,2,3))): bx('ct',u,u+w,.35,.9,z0,z0+h,cm[b],.02); u+=w+.05
        # price tags on the rail
        tb=mat('tagb',(.62,.62,.64,1),.40)[0]; s.tag=empty(W(0,-.118,-.180),AZ+math.pi,name='tag'); s.tag.rotation_euler=(math.radians(-7),0,AZ+math.pi); b=rbox('tag',(.92,.030,.31),.012,mat('tagh',(.70,.70,.72,1),.36)[0]); b.parent=s.tag; s.TW,s.TH=.86,.25; s.HO.append(b); s.tb=b
        for k in range(-5,60,2):
            if k==0 or k in(-1,1): continue
            o=rbox('tagx',(.62,.028,.27),.012,tb); o.location=W(k*1.0+.1,-.112,-.18); o.rotation_euler=(math.radians(-6),0,AZ+math.pi)
        # led, cut in lengths that can go out one by one
        for i,(a_,b_) in enumerate(SEG):
            for z in (H,2*H,0):
                dim=(1.0 if a_<5 else math.exp(-(a_-5)/9.0)); m=bpy.data.materials.new('led%d_%d'%(i,int(z*10))); m.use_nodes=True; n=m.node_tree; n.nodes.clear(); e=n.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(1,.95,1,1); o=n.nodes.new('ShaderNodeOutputMaterial'); n.links.new(e.outputs[0],o.inputs[0]); bx('led',a_+.04,b_-.04,.34,.42,z-.085,z-.062,m,.004); s.lit.append((i,e.inputs[1],(4.5 if z>0 else 3)*dim))
                if z>0: l=area('ledl',W((a_+b_)/2,.38,z-.10),W((a_+b_)/2,.9,0),(b_-a_-.05,.08),1,(.93,.90,1)); l.rotation_euler=(math.radians(16),0,AZ); s.lit.append((i,l.data,215*dim))
        # the other side of the aisle, the floor, the far end. Always soft: only colour, light and perspective arrive here
        R=random.Random(21); FL=-9.2; VO=-15.0
        def lamp(name,c_,w,key):
            m=bpy.data.materials.new(name); m.use_nodes=True; n=m.node_tree; n.nodes.clear(); e=n.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(*c_,1); o=n.nodes.new('ShaderNodeOutputMaterial'); n.links.new(e.outputs[0],o.inputs[0]); s.lit.append((key,e.inputs[1],w)); return m
        fm=mat('floor',(.020,.017,.032,1),.16)[0]; bx('floor',-20,120,VO-6,6,FL-.1,FL,fm,.001)
        bd=mat('b2m',(.012,.010,.022,1),.5)[0]
        for zi,z in enumerate((-7.6,-3.8,0,3.8,7.6)):
            bx('ob',-10,110,VO-4,VO,z-.10,z,bd)
            for i,(a_,b_) in enumerate([(-10+12*i_,-10+12*(i_+1)) for i_ in range(10)]):
                k_=20+i; bx('ol',a_+.1,b_-.1,VO-.02,VO+.04,z-.10,z-.03,lamp('ol%d_%d'%(zi,i),R.choice(((.62,.40,1),(.95,.85,1),(.30,.85,1),(.62,.40,1))),R.uniform(1.4,3.6),k_),.004)
                g=area('og',W((a_+b_)/2,VO-.3,z+3.5),W((a_+b_)/2,VO-1.4,z),(12,.2),1,(.9,.82,1)); g.rotation_euler=(math.radians(-18),0,AZ+math.pi); s.lit.append((k_,g.data,26))
            u=-8
            while u<100:
                w=R.uniform(.9,2.0); hh=R.uniform(1.4,2.9); b=R.choice(range(6))
                for q_ in range(R.choice((1,2,3))): bx('oc',u,u+w,VO-1.6,VO-.5,z,z+hh,cm[b],.02); u+=w+.08
        bx('end',112,113,-40,30,FL,30,bd); bx('sign',111,111.5,VO+2.5,VO+11,5.2,7.4,lamp('sign',(.05,.55,.62),.62,30),.01)
        for i in range(26):
            p=W(R.uniform(16,105),R.uniform(VO-.2,VO+9),R.choice((-5.4,-1.5,2.3,6.1,9.8,13))+R.uniform(-.3,.3)); bpy.ops.mesh.primitive_uv_sphere_add(radius=R.uniform(.07,.16),location=p,segments=12,ring_count=8); bpy.context.object.data.materials.append(lamp('bk%d'%i,R.choice((VIO,TEAL,(1,.72,.35),VIO,TEAL)),R.uniform(6,20),20+int(R.uniform(0,10))))
        for i in range(9): bx('ceil',6+i*11,9.4+i*11,VO+4,VO+10.5,16.9,17,lamp('ceil%d'%i,(.80,.72,1),(1.6 if i%3 else 4.2),21+i),.01)
        for n_,l_,t_,sz,e_,c_ in (('rimT',(2.6,1.5,1.3),(0,0,.5),(.30,2.6),120,TEAL),('rimV',(-2.3,1.4,1.2),(0,0,.5),(.30,2.4),110,VIO),('key',(-3.2,-3.6,3.0),(0,0,.55),(.9,.6),85,WHITE),('fill',(2.4,-6,.6),(0,0,.5),(2,2),10,(.6,.55,1))): only(area(n_,l_,t_,sz,e_,c_),s.HO,n_)
        s.cam=camera((0,-10,.4),(0,0,.4),108)
    def cream(s,i): m,_=mat('cream%d'%i,(.42,.22,.09,1) if i%3 else (.55,.10,.06,1),.3); return m
    def view(s,loc,tgt,mm,f,focus,shift=(0,0),ratio=1.35):
        c=s.cam; c.location=loc; q=(V3(tgt)-V3(loc)).to_track_quat('-Z','Y'); c.rotation_mode='QUATERNION'; c.rotation_quaternion=q; lens(c,mm,f,focus,ratio=ratio,shift=shift)
    def light(s,k):
        """k: 0 all on .. 1 all dark; the far end goes first"""
        for i,h,w in s.lit:
            if i>=100: at=.02+.55*((i-100)*37%46)/46; on=1-ss((k-at)/.03)
            elif i>=20: at=.02+.62*(1-(i-20)/10); d=(k-at)/.05; on=1 if d<0 else (.2 if d<.3 else .7 if d<.55 else 0)
            else:
                at=.06+.80*(1-i/(len(SEG)-1)); d=(k-at)/.05; on=1 if d<0 else (.18 if d<.35 else .75 if d<.6 else .05 if d<.8 else 0)
            v=w*on
            if hasattr(h,'energy'): h.energy=max(v,0)
            else: h.default_value=v
        s.w.node_tree.nodes['Background'].inputs[1].default_value=1-ss(k)*.8
    alpha=False
    def shot(s,out): exr(s.sc); render(out)
A0=dict(d=5.2,h=.64,mm=54,f=1.7,sx=-.205,sy=-.016)
def start(t): return Shelf(t)
NZ=26
CZ=dict(a=(-2.0,-2.5,.66,21,44),b=(-6.2,-4.9,1.45,13.5,36))
def last(S,f):
    """60..85: the lamps come back one after another, nearest first, and everything on the shelves carries the same name"""
    k=(f-60)/(NZ-1); u=s5(k*.98+.02); a,b=CZ['a'],CZ['b']; q=[L(x,y,u) for x,y in zip(a,b)]; l=W(q[0],q[1],q[2]); an=math.radians(114-q[3]); d=V3((math.cos(an),math.sin(an),-.012)); S.root.location.z=0
    for i,h,w in S.lit:
        if i>=20: at=.30+.55*(((i-20)*7)%10)/10
        else: at=-.03+.075*max(0,i-1)
        e=(k-at)/.05; on=0 if e<0 else .7 if e<.22 else .12 if e<.45 else .9 if e<.62 else .4 if e<.8 else 1
        v=w*on*(1.9 if i<20 else .42)
        if hasattr(h,'energy'): h.energy=v
        else: h.default_value=v
    S.w.node_tree.nodes['Background'].inputs[1].default_value=.2+.8*k
    for n in ('rimT','rimV','key','fill'):
        o=bpy.data.objects.get(n); o.data.energy={'rimT':120,'rimV':110,'key':85,'fill':10}[n]*(1-.86*ss(k*2.2))
    S.view(l,l+d*8,q[4],2.6,(W(0,0,.4)-l).length*.96,(0,L(.01,.035,u)),1.2); return dict(f=f,lift=0)
LA=dict(rimT=((2.6,1.5,1.3),(0,0,.5)),rimV=((-2.3,1.4,1.2),(0,0,.5)),key=((-3.2,-3.6,3.0),(0,0,.55)))
def lamps(S,x):
    """the hand that leads the camera carries the lamps as well: x -1 .. 1, in the middle they stand where they stand in the next take"""
    for n,g,ex in (('rimT',30,.35),('rimV',30,-.35),('key',-34,0)):
        o=bpy.data.objects[n]; p,t=LA[n]; a=math.radians(-g*x); c,q=math.cos(a),math.sin(a); l=V3((p[0]*c-p[1]*q,p[0]*q+p[1]*c,p[2])); o.location=l; o.rotation_euler=(V3(t)-l).to_track_quat('-Z','Y').to_euler(); o.data.energy={'rimT':120,'rimV':110,'key':85}[n]*(1+ex*x)
def frame(S,f):
    """0..12 the operator looks round the jar, 20..52 the lights go"""
    if f>=60: return last(S,f)
    HL=(0,-A0['d'],A0['h'])
    if f<20: k=0; u=0; yaw=math.radians((f-6)*1.35)
    else: k=(f-20)/26; u=s5((f-22)/30); yaw=0
    if f<20: lamps(S,(f-6)/6)
    S.light(cl(k)); lift=.25*ss((f-34)/18) if f>=20 else 0; S.root.location.z=lift
    l0=V3((math.sin(yaw)*A0['d'],-math.cos(yaw)*A0['d'],HL[2])); t0=V3((0,0,HL[2])); l=l0.lerp(V3((0,-7.6,.92)),u); t=t0.lerp(V3((0,0,.66)),u); foc=(l-V3((0,-.42,.40+lift))).length; S.view(l,t,L(A0['mm'],100,u),math.exp(L(math.log(A0['f']),math.log(2.0),u)),foc,(L(A0['sx'],-.19,u),L(A0['sy'],.02,u)),L(1.35,1.0,u)); return dict(f=f,lift=lift)
def matrices(S,f):
    S.sc.render.resolution_x,S.sc.render.resolution_y=1920,1050
    c=S.cam; bpy.context.view_layer.update(); r=S.sc.render; P=c.calc_matrix_camera(bpy.context.evaluated_depsgraph_get(),x=r.resolution_x,y=r.resolution_y)@c.matrix_world.inverted(); fl=lambda M:[round(x,6) for row in M for x in row]; return dict(jar=fl(P@S.root.matrix_world),tag=fl(P@S.tag.matrix_world))
if __name__=='__main__' and not os.environ.get('FJOB'):
    import time
    a=sys.argv[1:]; w=int(a[0]); T=time.time(); S=Shelf(dict(spp=int(a[1]),rx=w,ry=int(round(w/1.828/2)*2),gpu=False,q=float(a[2]),fin='fin' in a)); print('>> set',time.time()-T); D='/home/claude/work/film/out/'+a[4]+'/'; os.makedirs(D,exist_ok=True)
    if 'one' in a: S.sc.render.threads_mode='FIXED'; S.sc.render.threads=1
    for f in eval(a[3]):
        if os.path.exists(D+f'{f:04d}.exr'): continue
        frame(S,f); S.shot(D+f'{f:04d}.exr'); print('>>',f,round(time.time()-T,1),flush=True)

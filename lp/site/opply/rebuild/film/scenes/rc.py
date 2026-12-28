# the till at night: paper climbs out of the printer as fast as the page is scrolled
from fl import *; import numpy as np, json
cl=lambda x,a=0.,b=1.:max(a,min(b,x)); L=lambda a,b,t:a+(b-a)*t; ss=lambda t:(lambda q:q*q*(3-2*q))(cl(t))
PWD=.80; NF=20   # paper width; frames until the paper has left the picture at the top
LEN=[.05+(1.66-.05)*(i/(NF-1)) for i in range(NF)]
def path(length,n=90):
    """side view of the paper: distance along it, y towards the back, z up. The free end keeps the curl of the roll"""
    s=np.linspace(0,length,n); th=.030+.10*np.sin(np.clip(s/2.6,0,1)*math.pi)-.21*np.clip((s-1.0)/1.8,0,1)**1.6; tip=length-s; th=th-1.15*np.exp(-tip/.16)*min(1,length/.5)-.30*np.exp(-tip/.5)*min(1,length/.8); ds=s[1]-s[0]; y=np.concatenate([[0],np.cumsum((np.sin(th[1:])+np.sin(th[:-1]))*.5*ds)]); z=np.concatenate([[0],np.cumsum((np.cos(th[1:])+np.cos(th[:-1]))*.5*ds)]); return s,y,z
class Till:
    def __init__(s,t):
        reset(); s.sc=film(t.get('spp',64),t.get('rx',1920),t.get('ry',1050),t.get('gpu',True)); s.w=world((.010,.008,.024),1); R=random.Random(5)
        pl,tt=mat('abs',(.022,.020,.034,1),.42); n=noise_(tt,120,2,.6); bp=bump(tt,n.outputs[0],.22,.004); tt.l(bp.outputs[0],tt.b.inputs['Normal']); k=timg(tt,'marks.png',False,.6,'Object',True); tt.l(rng_(tt,k.outputs[0],.34,.55),tt.b.inputs['Roughness']); al=f_alu('cut',(.18,.32)); dk=mat('dk',(.006,.005,.010,1),.6)[0]
        # printer: front, back, the slot between them, a saw edge
        a=rbox('front',(1.62,.95,1.30),.085,pl); a.location=(0,-.545,-.70); b=rbox('back',(1.62,1.40,1.42),.10,pl); b.location=(0,.80,-.66); sl=rbox('gap',(1.40,.10,1.1),.01,dk); sl.location=(0,.02,-.70)
        for sx in (-1,1): c=rbox('cheek',(.16,.30,1.30),.05,pl); c.location=(sx*.735,.02,-.68)
        v=[];f=[]; m=52; W_=.90
        for i in range(m+1):
            x=-W_/2+W_*i/m; h=.022 if i%2 else .000; b0=len(v); v+=[(x,-.062,.0+h),(x,-.050,.0+h),(x,-.050,-.10),(x,-.075,-.10)]
            if i: q=b0-4; f+=[(q,q+1,b0+1,b0),(q+1,q+2,b0+2,b0+1),(q+3,q,b0,b0+3)]
        c=mesh_obj('saw',v,f,None,False); c.data.materials.append(al); c=rbox('sawb',(1.02,.05,.045),.008,al); c.location=(0,-.095,-.045)
        for x in (-.44,.44): o=lathe('scr',[(0,-.006),(.018,-.006),(.018,.004),(0,.005)],20); o.rotation_euler=(math.pi/2,0,0); o.location=(x,-.122,-.045); o.data.materials.append(al)
        led=rbox('led',(.13,.02,.030),.012,f_emit('led',TEAL,26)); led.location=(.60,-1.02,-.20); area('ledl',(.60,-1.10,-.17),(.60,-1.4,-.4),(.13,.03),.12,TEAL)
        # counter, a card reader and the dark shop behind
        ct=mat('ct',(.030,.024,.060,1),.22)[0]; o=rbox('ct',(40,14,.3),.05,ct); o.location=(0,3.2,-1.50)
        for i in range(30):
            p=(R.uniform(-9,9),R.uniform(9,34),R.uniform(-1.2,8)); bpy.ops.mesh.primitive_uv_sphere_add(radius=R.uniform(.025,.075)*(p[1]/16),location=p,segments=12,ring_count=8); bpy.context.object.data.materials.append(f_emit('b%d'%i,R.choice((VIO,TEAL,VIO,(1,.80,.92),(1,.55,.16))),R.uniform(4,26)))
        for i in range(5): o=rbox('sh',(26,1.2,.18),.02,mat('shm',(.02,.016,.05,1),.5)[0]); o.location=(0,26,-1+i*2.6); e=rbox('shl',(26,.1,.10),.02,f_emit('shl',(.50,.28,1),.55)); e.location=(0,25.3,-1.15+i*2.6)
        s.pm,tt=mat('therm',(.86,.85,.865,1),.50); n=noise_(tt,240,2,.6); n2=noise_(tt,5,3,.5); h=math_(tt,'ADD',math_(tt,'MULTIPLY',n.outputs[0],.05),n2.outputs[0]); bp=bump(tt,h,.18,.006); tt.l(bp.outputs[0],tt.b.inputs['Normal']); tt.set(Specular_IOR_Level=.42,Coat_Weight=.10,Coat_Roughness=.30); s.paper=None
        area('key',(-2.3,-3.4,3.3),(0,0,1.1),(1.7,1.3),250,(1,.965,.95)); area('rt',(2.7,1.5,1.7),(0,0,.9),(.5,3.0),150,TEAL); area('rv',(-2.6,1.7,1.5),(0,0,.9),(.5,3.0),190,VIO); area('low',(0,-3.2,-.5),(0,0,-.1),(2.4,.5),30,(.55,.45,1))
        s.cam=camera((0,-5.4,1.1),(0,0,.95),85)
    def put(s,length):
        if s.paper: bpy.data.objects.remove(s.paper)
        S_,y,z=path(length); n=len(S_); nx=65; v=[];f=[]
        for i in range(n):
            for j in range(nx): x=(j/(nx-1)-.5)*PWD; cup=.016*math.cos((j/(nx-1)-.5)*math.pi)*min(1,S_[i]/.5); v.append((x,y[i]+cup-.004,z[i]+(.011*(j%2) if i==n-1 else 0)))
        for i in range(n-1):
            for j in range(nx-1): a=i*nx+j; f.append((a,a+1,a+nx+1,a+nx))
        s.paper=mesh_obj('paper',v,f); s.paper.data.materials.append(s.pm); o=s.paper.modifiers.new('t','SOLIDIFY'); o.thickness=.0016
    alpha=False
    def shot(s,out): exr(s.sc); render(out)
CAM=((-.36,-4.85,1.02),(0,0,.335),92,3.4)
def frame(S,f):
    S.put(LEN[f]); c=S.cam; l=V3(CAM[0]); c.location=l; c.rotation_mode='QUATERNION'; c.rotation_quaternion=(V3(CAM[1])-l).to_track_quat('-Z','Y'); lens(c,CAM[2],CAM[3],(l-V3((0,-.02,.42))).length); return dict(f=f)
def start(t): return Till(t)
def info(S):
    frame(S,NF-1); S.sc.render.resolution_x,S.sc.render.resolution_y=1920,1050; bpy.context.view_layer.update(); pv=[round(x,6) for r in S.cam.calc_matrix_camera(bpy.context.evaluated_depsgraph_get(),x=1920,y=1050)@S.cam.matrix_world.inverted() for x in r]; P=[]
    for l_ in LEN: s_,y,z=path(l_,46); P.append([round(float(v),4) for q in zip(s_,y,z) for v in q])
    return dict(pv=pv,p=P,w=PWD,len=[round(x,4) for x in LEN])
if __name__=='__main__' and not os.environ.get('FJOB'):
    import time
    a=sys.argv[1:]; w=int(a[0]); T=time.time(); S=Till(dict(spp=int(a[1]),rx=w,ry=int(round(w/1.8286/2)*2),gpu=False)); print('>> set',time.time()-T); DD='/home/claude/work/film/out/'+a[4]+'/'; os.makedirs(DD,exist_ok=True)
    if 'one' in a: S.sc.render.threads_mode='FIXED'; S.sc.render.threads=1
    for f in eval(a[3]):
        if os.path.exists(DD+f'{f:04d}.exr'): continue
        frame(S,f); S.shot(DD+f'{f:04d}.exr'); print('>>',f,round(time.time()-T,1),flush=True)

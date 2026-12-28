# a night corridor of light boxes. One step of it repeats for ever, the pictures and the words are hung by the page
from fl import *
cl=lambda x,a=0.,b=1.:max(a,min(b,x)); L=lambda a,b,t:a+(b-a)*t
P=36.0; BW,BH,BZ=17.0,13.6,4.6; NF=18; EX=0.0   # EX: a taller room for the upright film
def TX(n):
    for d in (D+'/tex',os.environ.get('OPTEX',''),os.path.expanduser('~/claude-blend/assets/openfull2/tex'),'/mnt/user-data/uploads/claude-blend/assets/openfull2/tex'):
        if d and os.path.exists(d+'/'+n): return d+'/'+n
    raise FileNotFoundError(n)
def img(t,n,srgb,scale,coord='Object'):
    tc=t.n('ShaderNodeTexCoord'); mp=t.n('ShaderNodeMapping'); mp.inputs['Scale'].default_value=scale; t.l(tc.outputs[coord],mp.inputs[0]); i=t.n('ShaderNodeTexImage'); i.image=bpy.data.images.load(TX(n),check_existing=True); i.image.colorspace_settings.name='sRGB' if srgb else 'Non-Color'; i.extension='REPEAT'; t.l(mp.outputs[0],i.inputs[0]); return i
class Hall:
    def __init__(s,t):
        reset(); s.sc=film(t.get('spp',64),t.get('rx',1920),t.get('ry',1050),t.get('gpu',True)); s.w=world((.010,.008,.026),1)
        # floor: ground concrete under resin, it mirrors softly
        m,tt=mat('fl',(1,1,1,1),.2); a=img(tt,'concrete_floor_02_diff_2k.jpg',True,(1/P,1/P,1)); g=tt.n('ShaderNodeRGBToBW'); tt.l(a.outputs[0],g.inputs[0]); mx=tt.n('ShaderNodeVectorMath'); mx.operation='SCALE'; mx.inputs[0].default_value=(.060,.050,.105); tt.l(rng_(tt,g.outputs[0],.55,1.35,.2,.7),mx.inputs['Scale']); tt.l(mx.outputs[0],tt.b.inputs['Base Color']); r=img(tt,'concrete_floor_02_rough_2k.jpg',False,(1/P,1/P,1)); pd=noise_(tt,.105,4,.52); wet=rng_(tt,pd.outputs[0],0,1,.44,.56); dry=rng_(tt,r.outputs[0],.16,.44,.3,.8); rr=mixc(tt,wet,(.015,.015,.015),dry); tt.l(rr,tt.b.inputs['Roughness']); n=img(tt,'concrete_floor_02_nor_gl_2k.jpg',False,(1/P,1/P,1)); nm=nmap(tt,n,.30); w3=noise_(tt,.8,3,.5); bp=bump(tt,w3.outputs[0],.05,.05); tt.l(nm.outputs[0],bp.inputs['Normal']); tt.l(bp.outputs[0],tt.b.inputs['Normal']); tt.set(Specular_IOR_Level=.62)
        bpy.ops.mesh.primitive_plane_add(size=1,location=(0,-30,0)); f=bpy.context.object; f.scale=(400,80,1); bpy.ops.object.transform_apply(scale=True); f.data.materials.append(m)
        # wall: tall painted panels with a shadow gap, a dark skirting
        wm,tt=mat('wl',(.040,.024,.125,1),.42); n=noise_(tt,.9,5,.55); tt.l(rng_(tt,n.outputs[0],.34,.52,.3,.7),tt.b.inputs['Roughness']); n2=noise_(tt,26,2,.5); bp=bump(tt,n2.outputs[0],.10,.02); tt.l(bp.outputs[0],tt.b.inputs['Normal']); dk=mat('dk',(.008,.007,.016,1),.5)[0]; al=f_alu('fr',(.22,.36))
        for i in range(-6*3,6*3): b=rbox('pn',(P/3-.10,1,23.2+EX),.05,wm); b.location=((i+.5)*P/3,.5,1.0+11.6+EX/2)
        b=rbox('bk',(400,1,30+EX),.01,dk); b.location=(0,1.05,14+EX/2); b=rbox('sk',(400,.6,.9),.03,dk); b.location=(0,.18,.45)
        # ceiling: dark, with a slot of light close to the wall and a second one behind the camera
        b=rbox('ce',(400,80,.5),.01,dk); b.location=(0,-30,25.2+EX); b=rbox('co',(400,.3,1.2),.02,dk); b.location=(0,-2.2,24.4+EX)
        for i in range(-6,7):
            e=rbox('sl',(P-3,.5,.1),.02,f_emit('sl',(.45,.30,1),2.4)); e.location=((i+.5)*P,-1.1,24.7+EX); a=area('sla',((i+.5)*P,-1.1,24.5+EX),((i+.5)*P,-.4,0),(P-3,.5),900,(.42,.26,1))
        # boxes
        for i in range(-6,7):
            x=i*P
            for w_,h_,dx,dz in ((BW+1.0,.5,0,-BH/2-.25),(BW+1.0,.5,0,BH/2+.25),(.5,BH,-BW/2-.25,0),(.5,BH,BW/2+.25,0)): b=rbox('fr',(w_,.9,h_),.06,al); b.location=(x+dx,-.95,BZ+BH/2+dz)
            e=rbox('scr',(BW,.1,BH),.005,f_emit('scr',(1,1,1),1.0)); e.location=(x,-1.12,BZ+BH/2); a=area('scl',(x,-1.5,BZ+BH/2),(x,-20,BZ+BH/2-5.0),(BW-1,BH-1),5200,(1,1,1)); a.data.spread=math.radians(150); a.visible_camera=False; a.visible_glossy=False
            # light behind the box runs round it on the wall
            for (dx,dz,w_,h_,ax) in ((0,BH/2+.35,BW+.6,.22,0),(0,-BH/2-.35,BW+.6,.22,0),(-BW/2-.35,0,.22,BH+.6,0),(BW/2+.35,0,.22,BH+.6,0)):
                a=area('halo',(x+dx,-.10,BZ+BH/2+dz),(x+dx*1.25,.6,BZ+BH/2+dz*1.25),(w_,h_),1100 if dx==0 else 900,(.50,.30,1) if (dz>0 or dx<0) else (.10,.72,.85)); a.visible_glossy=True
        # opposite side: far blinds of the closed shops, only there to be reflected and to give depth
        R=random.Random(4)
        for i in range(-20,21): b=rbox('op',(P/6-.3,.6,22),.05,wm); b.location=((i+.5)*P/6,-62,11.5)
        s.cam=camera((0,-27,13),(0,0,12),30)
    alpha=False
    def shot(s,out): exr(s.sc); render(out)
CAM=dict(y=-37.0,z=6.2,mm=27,yaw=13,dx=2.0,f=2.4)
def pose(S,x):
    c=S.cam; a=math.radians(CAM['yaw']); c.location=(x+CAM['dx'],CAM['y'],CAM['z']); c.rotation_mode='XYZ'; c.rotation_euler=(math.pi/2,0,-a); lens(c,CAM['mm'],CAM['f'],-CAM['y']/math.cos(a)-1,shift=(0,.030))
NB=16
def back(S,f):
    """100..115: from a picture that fills the lens to the place where the walk begins"""
    u=(f-100)/(NB-1); u=u*u*u*(u*(u*6-15)+10); a=math.radians(CAM['yaw']); d0=BW*CAM['mm']/36*.985; c=S.cam; yy=L(math.log(d0),math.log(-CAM['y']-1.17),u); c.location=(L(0,CAM['dx'],u),-1.17-math.exp(yy),L(BZ+BH/2,CAM['z'],u)); c.rotation_mode='XYZ'; c.rotation_euler=(math.pi/2,0,-a*u); lens(c,CAM['mm'],L(5.6,CAM['f'],u),math.exp(yy)/math.cos(a*u),shift=(0,.030*u))
def frame(S,f): 
    if f>=100: back(S,f); return dict(f=f)
    pose(S,P*f/NF); return dict(f=f)
def start(t): return Hall(t)
def pv(S,f):
    frame(S,f); S.sc.render.resolution_x,S.sc.render.resolution_y=1920,1050; bpy.context.view_layer.update(); return [round(x,6) for r in S.cam.calc_matrix_camera(bpy.context.evaluated_depsgraph_get(),x=1920,y=1050)@S.cam.matrix_world.inverted() for x in r]
if __name__=='__main__' and not os.environ.get('FJOB'):
    import time
    a=sys.argv[1:]; w=int(a[0]); T=time.time(); S=Hall(dict(spp=int(a[1]),rx=w,ry=int(round(w/1.8286/2)*2),gpu=False,q=float(a[2]))); print('>> set',time.time()-T); DD='/home/claude/work/film/out/'+a[4]+'/'; os.makedirs(DD,exist_ok=True)
    if 'one' in a: S.sc.render.threads_mode='FIXED'; S.sc.render.threads=1
    for f in eval(a[3]):
        if os.path.exists(DD+f'{f:04d}.exr'): continue
        frame(S,f); S.shot(DD+f'{f:04d}.exr'); print('>>',f,round(time.time()-T,1),flush=True)

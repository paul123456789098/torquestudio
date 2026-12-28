# powers of three: one lid, then more, then so many that they draw the mark of Brain. Seen straight from above, no perspective, so every picture fits into the next
from fl import *; import numpy as np
P=.965; W0=1.42; K=3.0; NXY=(68,51)
def ringmask(x,y):
    """open ring of Brain, units of lids. returns 0..1 and the place along the ring"""
    r=np.hypot(x,y); a=np.degrees(np.arctan2(-y,x))%360   # clockwise from the right, like canvas
    R=21.5; w=6.9; a0,a1=.62*180,.12*180+360; ins=(np.abs(r-R)<w); t=((a-a0)%360)/(a1-a0); on=ins&(t<=1); t=np.where(((a-a0)%360)>(a1-a0+360)/2,0,t)
    for e in (a0,a1): on|=(np.hypot(x-R*np.cos(np.radians(e)),y+R*np.sin(np.radians(e)))<w)
    return on,np.clip(t,0,1)
class Lids:
    def __init__(s,t):
        reset(); s.sc=film(t.get('spp',64),t.get('rx',2560),t.get('ry',1400),t.get('gpu',True)); q=t.get('q',1.0); w=bpy.data.worlds.new('w'); s.sc.world=w; w.use_nodes=True; n=w.node_tree; N=n.nodes.new; bg=n.nodes['Background']
        # a sky for lacquer to mirror: two long lamps and a dim room, the same for every lid
        tc=N('ShaderNodeTexCoord'); sp=N('ShaderNodeSeparateXYZ'); n.links.new(tc.outputs['Generated'],sp.inputs[0])
        def m_(op,a,b=None):
            k=N('ShaderNodeMath'); k.operation=op
            for i,v in enumerate((a,b)):
                if v is None: continue
                n.links.new(v,k.inputs[i]) if hasattr(v,'links') else setattr(k.inputs[i],'default_value',v)
            return k.outputs[0]
        def box(cx,cy,hx,hy,so):
            ax=m_('ABSOLUTE',m_('SUBTRACT',sp.outputs[0],cx)); ay=m_('ABSOLUTE',m_('SUBTRACT',sp.outputs[1],cy)); f=lambda v,h:m_('SUBTRACT',1,m_('MINIMUM',1,m_('MAXIMUM',0,m_('DIVIDE',m_('SUBTRACT',v,h),so)))); return m_('MULTIPLY',f(ax,hx),f(ay,hy))
        up=m_('GREATER_THAN',sp.outputs[2],.05); a=m_('MULTIPLY',box(-.34,.36,.06,.30,.05),up); b=m_('MULTIPLY',box(.46,-.10,.045,.34,.06),up)
        mx=N('ShaderNodeVectorMath'); mx.operation='SCALE'; mx.inputs[0].default_value=(1,.95,.98); n.links.new(a,mx.inputs['Scale']); my=N('ShaderNodeVectorMath'); my.operation='SCALE'; my.inputs[0].default_value=(.30,.78,.95); n.links.new(b,my.inputs['Scale']); m1=N('ShaderNodeVectorMath'); m1.operation='SCALE'; n.links.new(mx.outputs[0],m1.inputs[0]); m1.inputs['Scale'].default_value=9; m2=N('ShaderNodeVectorMath'); m2.operation='SCALE'; n.links.new(my.outputs[0],m2.inputs[0]); m2.inputs['Scale'].default_value=5
        zg=N('ShaderNodeMapRange'); zg.interpolation_type='SMOOTHERSTEP'; zg.inputs['From Min'].default_value=-.075; zg.inputs['From Max'].default_value=.105; zg.inputs['To Min'].default_value=.0; zg.inputs['To Max'].default_value=1; n.links.new(m_('ADD',sp.outputs[0],m_('MULTIPLY',sp.outputs[1],.6)),zg.inputs[0]); nz=m_('MULTIPLY',zg.outputs[0],m_('GREATER_THAN',sp.outputs[2],.93)); m3=N('ShaderNodeVectorMath'); m3.operation='SCALE'; m3.inputs[0].default_value=(1.15,1.05,1.30); n.links.new(nz,m3.inputs['Scale']); a3=N('ShaderNodeVectorMath'); n.links.new(m1.outputs[0],a3.inputs[0]); n.links.new(m3.outputs[0],a3.inputs[1]); m1=a3
        ad=N('ShaderNodeVectorMath'); n.links.new(m1.outputs[0],ad.inputs[0]); n.links.new(m2.outputs[0],ad.inputs[1]); ae=N('ShaderNodeVectorMath'); n.links.new(ad.outputs[0],ae.inputs[0]); ae.inputs[1].default_value=(.030,.024,.070); n.links.new(ae.outputs[0],bg.inputs[0]); bg.inputs[1].default_value=1
        d=bpy.data.lights.new('sun','SUN'); d.angle=math.radians(7); d.energy=5.2; d.color=(1,.93,.95); so=link(bpy.data.objects.new('sun',d)); so.rotation_euler=(math.radians(64),0,math.radians(38))
        cols=[('teal','#2FD2D4'),('teal2','#25BFC6'),('teal3','#5BE4E2'),('vio','#6A2BF0'),('vio2','#7A3BFF'),('ink','#1B1460'),('lil','#B79CFF')]; M={k:f_lid(c) for k,c in cols}
        l1,l2=lid(96 if q<.9 else 144); me=l1.data; me.materials.clear(); me.materials.append(M['teal']); MM={}
        for k in M: q_=me.copy(); q_.materials.clear(); q_.materials.append(M[k]); MM[k]=q_
        bpy.data.objects.remove(l1); bpy.data.objects.remove(l2)
        RG=np.random.default_rng(5); nx,ny=NXY; ob=[]; c=bpy.data.collections.new('lids'); s.sc.collection.children.link(c)
        for j in range(-ny,ny+1):
            for i in range(-nx,nx+1):
                on,tt=ringmask(np.array(float(i)),np.array(float(j))); r=RG.random()
                if i==0 and j==0: k='vio'
                elif bool(on): u=float(tt); k='vio' if r<.62-.5*u else 'vio2' if r<.95-.75*u else 'ink'
                else: k='teal' if r<.46 else 'teal2' if r<.74 else 'teal3' if r<.965 else 'lil'
                o=bpy.data.objects.new('l',MM[k]); g=(0,0) if i==0 and j==0 else RG.normal(0,.012,2); o.location=(i*P+g[0],j*P+g[1],RG.normal(0,.006)); tl=RG.normal(0,.026,2) if (i or j) else (0,0); o.rotation_euler=(tl[0],tl[1],RG.uniform(0,6.28)); c.objects.link(o)
        # sticker on the middle one, waits for the name
        Z=.142; st=lathe('sticker',[(0,Z+.0056),(.3215,Z+.0056),(.3230,Z+.0044),(.3230,Z-.0020)],160); st.data.materials.append(f_paper())
        # glass shoulders and dark boxes under them
        fl_=mat('under',(.012,.009,.030,1),.6)[0]; bpy.ops.mesh.primitive_plane_add(size=300,location=(0,0,-.55)); bpy.context.object.data.materials.append(fl_)
        dust(int(700*q),lambda R_:(R_.uniform(-2.2,2.2),R_.uniform(-1.2,1.2),Z-.004 if R_.random()<.7 else Z-.006),4,size=(.0007,.0020),fib=0)
        s.cam=camera((0,0,60),(0,0,0),50); s.cam.data.type='ORTHO'; s.cam.data.clip_end=200; s.cam.rotation_euler=(0,0,0)
    alpha=False
    def shot(s,out): exr(s.sc); render(out)
def frame(S,f):
    S.cam.data.ortho_scale=W0*K**f; r=S.sc.render; r.resolution_y=int(round(r.resolution_x/(1.25 if f==4 else 1.8286)/2)*2); return dict(f=f)   # the last one hangs in the corridor, so it is taller
def start(t): return Lids(t)
if __name__=='__main__' and not os.environ.get('FJOB'):
    import time
    a=sys.argv[1:]; w=int(a[0]); T=time.time(); S=Lids(dict(spp=int(a[1]),rx=w,ry=int(round(w/1.8286/2)*2),gpu=False,q=float(a[2]))); print('>> set',time.time()-T); DD='/home/claude/work/film/out/'+a[4]+'/'; os.makedirs(DD,exist_ok=True)
    for f in eval(a[3]): frame(S,f); S.shot(DD+f'{f:04d}.exr'); print('>>',f,round(time.time()-T,1),flush=True)

# the same ground after dark: masts, lamps, night air. shared by the night shots
from bowl import *; from anim import *; from lib import *; import time
TW=[(92,92),(92,-92),(-92,92),(-92,-92)]
def lampmat(): m=M('hot'); e=m.n('Emission',{'Color':(1,.94,.84),'Strength':1.}); m.t.links.new(e.outputs[0],m.out.inputs['Surface']); return m.m,e
def masts(s,K,show=(0,1,2,3),power=(1,1,1,1),glass=900):
    out=[]
    for i,(x,y) in enumerate(TW):
        d=np.array([-x*.85,-y*.85]); d=d/np.hypot(*d); a_=area((x+d[0]*.6,y+d[1]*.6,49.),(x*.12,y*.12,0),(7,5),110000*power[i]+.01,(1,.93,.82)); a_.visible_camera=False; e=None
        if i in show:
            pos,yaw=tower(s,K,x,y); mt,e=lampmat(); src=shell('hl',rrect(.46,.46,.08,8),lambda p,q:0,3,(.003,.01),.002,mt,back=False); src.rotation_euler=(math.pi/2,0,0); bpy.context.view_layer.update(); src=join([src]); hide(src); c,sn=math.cos(yaw),math.sin(yaw); scatter('hot%d'%i,src,pos+np.array([sn*.115,-c*.115,0]),rot=np.tile([math.radians(-20),0,yaw],(len(pos),1))); e.inputs['Strength'].default_value=glass*power[i]+.02
        out.append((a_,e))
    return out
def night(s,low=(.030,.022,.022),high=(.0035,.0060,.014),k=1.):
    w=bpy.data.worlds.new('n'); s.world=w; w.use_nodes=True; t=w.node_tree; t.nodes.clear(); tc=t.nodes.new('ShaderNodeTexCoord'); sx=t.nodes.new('ShaderNodeSeparateXYZ'); t.links.new(tc.outputs['Generated'],sx.inputs[0]); rp=t.nodes.new('ShaderNodeValToRGB'); t.links.new(sx.outputs[2],rp.inputs[0]); el=rp.color_ramp.elements; el[0].position=0; el[0].color=(*low,1); el[1].position=.45; el[1].color=(*high,1); b=t.nodes.new('ShaderNodeBackground'); t.links.new(rp.outputs[0],b.inputs[0]); b.inputs[1].default_value=k; o=t.nodes.new('ShaderNodeOutputWorld'); t.links.new(b.outputs[0],o.inputs[0]); return w
def track_near(wet=1.):
    m=M('tracknear'); p=m.pos(); a=m.noise(p,.7,6,.6); b=m.noise(p,6,6,.65); g=m.voro(p,430); g2=m.voro(p,430,'F1','Color'); tone=m.mix(m.sep(g2)[0],(.22,.030,.018),(.40,.075,.045)); tone=m.mix(m.rng(b,.45,.8,0,.45),tone,(.11,.022,.016)); pud=m.mul(m.rng(m.add(m.mul(a,.72),m.mul(b,.28)),.445,.56,0,1,True),wet); tone=m.mix(m.mul(pud,.55),tone,(.045,.010,.007)); tone=m.mix(m.mul(m.sub(1,pud),.35*wet),tone,(.10,.018,.012))
    h=m.mixf(pud,m.math('SUBTRACT',0,g),0); rip=m.mul(m.noise(p,9,3,.5),.04); m.pbr(Base_Color=tone,Roughness=m.mixf(pud,m.rng(b,.3,.7,.50,.30),.05),Specular_IOR_Level=m.mixf(pud,.22,.5),Normal=m.bump(m.add(h,m.mul(pud,rip)),.0030,.9)); return m.m
def reel(s,P,cam,setcam,before,LIMIT=None):
    # one loop for every shot: feed the scene, set the camera on both ends of the shutter, render, skip what is done
    s.render.motion_blur_position='START'; s.render.use_persistent_data=True
    L=[int(q) for q in P['f'].split(',')] if ',' in P['f'] else list(range(*map(int,P['f'].split(':'))))
    for f in L:
        t=time.time()
        if f>=10**6 or t>float(os.environ.get('TX_LIMIT','9e18')) or os.path.exists(f"{P['out']}_{f:04d}.exr") and 'TX_LIMIT' in os.environ: continue
        s.frame_set(f); before(f)
        for q in(f,f+1): setcam(q); [cam.keyframe_insert(k,frame=q) for k in('location','rotation_quaternion')]
        setcam(f); s.frame_set(f); bpy.context.view_layer.update(); s.render.filepath=f"{P['out']}_{f:04d}"; bpy.ops.render.render(write_still=True); print('FRAME',f,round(time.time()-t,1),flush=True)
def args(P):
    for a in sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []: k,v=a.split('=',1); P[k]=v if isinstance(P[k],str) else eval(v)
    return P

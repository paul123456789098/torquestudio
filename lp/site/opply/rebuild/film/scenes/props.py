# loose things for the macro shots: nuts, cocoa beans, sugar cubes grown from crystals, dust
from fl import *
import numpy as np
def subdisp(o,lv,parts):
    """smooth, then push the surface with layered noise: parts = (scale, depth)"""
    sel(o); m=o.modifiers.new('s','SUBSURF'); m.levels=lv; m.render_levels=lv; bpy.ops.object.modifier_apply(modifier='s'); me=o.data; n=len(me.vertices); co=np.empty(n*3); no=np.empty(n*3); me.vertices.foreach_get('co',co); me.vertices.foreach_get('normal',no); co=co.reshape(-1,3); no=no.reshape(-1,3); d=np.zeros(n)
    for f in parts: d+=np.array([f(Vector(c)) for c in co])
    me.vertices.foreach_set('co',(co+no*d[:,None]).ravel()); me.update(); return o
def m_nut(dip=False,k=0):
    m,t=mat('fnut%d%d'%(dip,k),(.2,.08,.03,1),.42); tc=t.n('ShaderNodeTexCoord'); sp=t.n('ShaderNodeSeparateXYZ'); t.l(tc.outputs['Object'],sp.inputs[0]); at=math_(t,'ARCTAN2',sp.outputs[0],sp.outputs[1]); cb=t.n('ShaderNodeCombineXYZ'); t.l(math_(t,'SINE',at),cb.inputs[0]); t.l(math_(t,'COSINE',at),cb.inputs[1]); t.l(math_(t,'MULTIPLY',sp.outputs[2],1.6),cb.inputs[2])
    a=noise_(t,7.5,6,.62,vec=cb.outputs[0]); b=noise_(t,30,5,.7,vec=cb.outputs[0]); f=math_(t,'ADD',math_(t,'MULTIPLY',a.outputs[0],.65),math_(t,'MULTIPLY',b.outputs[0],.35))
    c=ramp(t,f,[(.30,(.060,.020,.008)),(.46,(.155,.058,.020)),(.60,(.27,.118,.045)),(.72,(.43,.225,.10))])
    pt=rng_(t,sp.outputs[2],0,1,.036,.062); pn=noise_(t,60,3,.6); pt=math_(t,'MULTIPLY',pt,rng_(t,pn.outputs[0],.3,1.25,.3,.7)); c=mixc(t,math_(t,'MINIMUM',pt,1),c,(.55,.38,.22)); t.l(c,t.b.inputs['Base Color']); t.l(rng_(t,b.outputs[0],.34,.58),t.b.inputs['Roughness']); h=math_(t,'ADD',b.outputs[0],math_(t,'MULTIPLY',a.outputs[0],.6)); bp=bump(t,h,.55,.006); t.l(bp.outputs[0],t.b.inputs['Normal']); t.set(Subsurface_Weight=.06,Subsurface_Scale=.02,Specular_IOR_Level=.42)
    if dip: # the lower part has been in chocolate
        q=noise_(t,9,3,.55); lim=math_(t,'ADD',sp.outputs[2],math_(t,'MULTIPLY',math_(t,'SUBTRACT',q.outputs[0],.5),.09)); k_=rng_(t,lim,1,0,.004,.010); d=t.n('ShaderNodeBsdfPrincipled'); d.inputs['Base Color'].default_value=(.052,.019,.0075,1); d.inputs['Roughness'].default_value=.17; d.inputs['Coat Weight'].default_value=.5; d.inputs['Coat Roughness'].default_value=.04; mx=t.n('ShaderNodeMixShader'); t.l(k_,mx.inputs[0]); t.l(t.b.outputs[0],mx.inputs[1]); t.l(d.outputs[0],mx.inputs[2]); t.l(mx.outputs[0],t.out.inputs['Surface'])
    return m
def nut_(seed=1,dip=False,lv=2):
    R=random.Random(seed); n,rr=44,22; v=[];f=[]
    ax=(R.uniform(.92,1.06),R.uniform(.88,1.0),R.uniform(.96,1.12))
    for j in range(rr+1):
        t=math.pi*j/rr
        for i in range(n):
            a=2*math.pi*i/n; z=math.cos(t); r=math.sin(t); x=r*math.sin(a); y=-r*math.cos(a); zz=z*1.0+(.20*math.exp(-((1-z)/.085)) if z>0 else 0)-(.07 if z<-.88 else 0); v.append((x*.077*ax[0],y*.077*ax[1],zz*.076*ax[2]))
    for j in range(rr):
        for i in range(n): i2=(i+1)%n; f.append((j*n+i,(j+1)*n+i,(j+1)*n+i2,j*n+i2))
    o=mesh_obj('nut',v,f); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.0004); bm.to_mesh(o.data); bm.free()
    def ridge(c): a=math.atan2(c.x,-c.y); k=min(1,(c.x*c.x+c.y*c.y)/.0022); return (.0011*math.sin(a*13+4*noise.noise(Vector((math.sin(a)*2,math.cos(a)*2,seed+c.z*6))))+.0016*noise.noise(Vector((math.sin(a)*9+seed,math.cos(a)*9,c.z*20))))*k
    subdisp(o,lv,[ridge,lambda c:.0045*noise.noise(c*16+Vector((seed*3,0,0))),lambda c:.0008*noise.noise(c*90)]); o.data.materials.append(m_nut(dip,seed%3)); [setattr(p,'use_smooth',True) for p in o.data.polygons]; return o
def m_bean(k=0):
    m,t=mat('fbean%d'%k,(.09,.035,.016,1),.5); tc=t.n('ShaderNodeTexCoord'); mp=t.n('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(26,26,5); t.l(tc.outputs['Object'],mp.inputs[0]); a=noise_(t,1,7,.66,vec=mp.outputs[0]); b=noise_(t,14,5,.65); f=math_(t,'ADD',math_(t,'MULTIPLY',a.outputs[0],.6),math_(t,'MULTIPLY',b.outputs[0],.4)); t.l(ramp(t,f,[(.32,(.030,.011,.006)),(.47,(.098,.036,.017)),(.60,(.175,.074,.036)),(.74,(.30,.155,.085))]),t.b.inputs['Base Color']); t.l(rng_(t,a.outputs[0],.36,.66),t.b.inputs['Roughness']); bp=bump(t,f,.7,.010); t.l(bp.outputs[0],t.b.inputs['Normal']); t.set(Specular_IOR_Level=.38); return m
def bean_(seed=3,lv=2):
    n,rr=40,22; v=[];f=[]
    for j in range(rr+1):
        t=math.pi*j/rr
        for i in range(n): a=2*math.pi*i/n; z=math.cos(t); r=math.sin(t)**.84; x=r*math.sin(a); y=-r*math.cos(a); w=1-.10*z; v.append((x*.066*w,y*.042*w-.010*(1-z*z),z*.120))
    for j in range(rr):
        for i in range(n): i2=(i+1)%n; f.append((j*n+i,(j+1)*n+i,(j+1)*n+i2,j*n+i2))
    o=mesh_obj('bean',v,f); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.0004); bm.to_mesh(o.data); bm.free(); s=Vector((seed*3.3,1,2)); subdisp(o,lv,[lambda c:.0075*noise.noise(c*13+s),lambda c:.0030*noise.noise(Vector((c.x*60,c.y*60,c.z*14))+s),lambda c:.0010*noise.noise(c*110+s)]); o.data.materials.append(m_bean(seed%2)); [setattr(p,'use_smooth',True) for p in o.data.polygons]; return o
def m_sugar():
    m,t=mat('fsugar',(.93,.93,.94,1),.16); t.set(Transmission_Weight=.42,IOR=1.54,Subsurface_Weight=.55,Subsurface_Scale=.05,Specular_IOR_Level=.6); t.b.inputs['Subsurface Radius'].default_value=(1,.92,.86); return m
def sugar_(seed=1,s=.17,n=5200,cr=(.0062,.0125)):
    """a pressed cube: a dull core under a skin of real crystals"""
    RG=np.random.default_rng(seed); bpy.ops.mesh.primitive_cube_add(size=1); o=bpy.context.object; o.scale=(s*.94,)*3; bpy.ops.object.transform_apply(scale=True); b=o.modifiers.new('b','BEVEL'); b.width=.012; b.segments=3; bpy.ops.object.modifier_apply(modifier='b'); core=o; m=m_sugar(); o.data.materials.append(m)
    q=RG.uniform(-.5,.5,(n,3)); ax=RG.integers(0,3,n); sg=RG.choice([-1,1],n); q[np.arange(n),ax]=sg*(.5-RG.uniform(0,.030,n)); q=np.sign(q)*np.minimum(np.abs(q),.5); e=np.sort(np.abs(q),1); k=np.clip((e[:,1]-.44)/.06,0,1)*np.clip((e[:,2]-.44)/.06,0,1); q*=(1-.035*k)[:,None]; keepm=RG.random(n)>.55*np.clip((e[:,0]-.36)/.14,0,1)*k; q=q[keepm]*s; n=len(q)
    base=np.array([[x,y,z] for x in(-1,1) for y in(-1,1) for z in(-1,1)],float)*.5; F=np.array([[0,1,3,2],[4,6,7,5],[0,4,5,1],[2,3,7,6],[0,2,6,4],[1,5,7,3]]); Q=RG.normal(0,1,(n,4)); Q/=np.linalg.norm(Q,axis=1,keepdims=True); w,x,y,z=Q.T; Rm=np.stack([1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w),2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w),2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)],1).reshape(-1,3,3); sz=RG.uniform(*cr,(n,1))*RG.uniform(.7,1.25,(n,3)); cut=1-.28*RG.random((n,8,1))*(RG.random((n,8,1))>.4)
    V=np.einsum('nij,nkj->nki',Rm,base[None]*sz[:,None]*cut)+q[:,None]; v=V.reshape(-1,3); f=(F[None]+np.arange(n)[:,None,None]*8).reshape(-1,4); c=mesh_obj('cr',v.tolist(),f.tolist(),None,False); c.data.materials.append(m); return join([core,c],'sugar')
if __name__=='__main__' and not os.environ.get('FJOB'):
    import subprocess,time
    reset(); s=film(40,960,526); world((.02,.018,.03),1); T=time.time(); a=nut_(1); b=nut_(5,True); c=bean_(3); d=sugar_(1); print('>>',time.time()-T)
    a.location=(-.25,0,.02); a.rotation_euler=(.5,.3,0); b.location=(-.06,-.08,-.02); b.rotation_euler=(-.5,.4,1); c.location=(.10,-.02,.03); c.rotation_euler=(.4,1.1,.3); d.location=(.31,.02,.0); d.rotation_euler=(.5,.4,.5)
    area('t',(.9,.7,.5),(0,0,0),(.3,1.2),22,TEAL); area('v',(-.9,.6,.4),(0,0,0),(.3,1.2),20,VIO); area('k',(-.6,-1.2,1.3),(0,0,0),(.5,.4),16,WHITE); q=camera((0,-3.2,.12),(0.02,0,0),100); lens(q,150,4,3.16); exr(s); render('/home/claude/work/film/out/pr.exr'); subprocess.run(['python3','/home/claude/work/film/look.py','/home/claude/work/film/out/pr.exr','/home/claude/work/shots/v.jpg','ev=.3,g=.02'])

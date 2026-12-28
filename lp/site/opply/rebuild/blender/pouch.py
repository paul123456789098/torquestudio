# stand-up pouch: parametric start shape, then cloth with pressure for natural film buckling
from oplib import *
W=1.52; H=2.16; SEAL=.065; TOP=.30; D=.40
def shape(u,v,side,seed=0):
    """u 0..1 across, v 0..1 up. side -1 front (-y), +1 back"""
    x=(u-.5)*W; z=v*H
    e=max(0,min(1,(min(u,1-u)*W-SEAL)/(W*.5-SEAL)))
    prof=math.sin(min(1,e*1.0)*math.pi/2)**.82
    zt=H-TOP; k=max(0,1-z/zt)
    depth=D*(k**.62)*(1+.10*math.sin(k*math.pi))
    y=side*depth*prof
    # width shrinks a little where the bag is deep
    x*=1-.055*(k**.8)
    # bottom front edge: lifts at the corners
    if v<.12: z+= (1-v/.12)*.05*(1-prof)**2
    return x,y,z
def build(nx=110,nz=150,frames=46,press=3.2,shrink=-.018,seed=1,name='pouch'):
    v=[];f=[];uv=[];pin={}
    rnd=random.Random(seed)
    def idx(s,i,j): return s*(nx+1)*(nz+1)+j*(nx+1)+i
    for s,side in enumerate((-1,1)):
        for j in range(nz+1):
            for i in range(nx+1):
                x,y,z=shape(i/nx,j/nz,side); v.append((x,y+side*.0008,z))
    for s in (0,1):
        for j in range(nz):
            for i in range(nx):
                q=(idx(s,i,j),idx(s,i+1,j),idx(s,i+1,j+1),idx(s,i,j+1)); u=[(i/nx,j/nz),((i+1)/nx,j/nz),((i+1)/nx,(j+1)/nz),(i/nx,(j+1)/nz)]
                if s: q=q[::-1]; u=[(1-a,b) for a,b in u[::-1]]
                f.append(q); uv+=u
    # base gusset closes the bottom (flat, slightly raised)
    for i in range(nx): f.append((idx(0,i+1,0),idx(0,i,0),idx(1,i,0),idx(1,i+1,0))); uv+=[(0,0)]*4
    o=mesh_obj(name,v,f,uv)
    g=o.vertex_groups.new(name='pin'); 
    for s in (0,1):
        for j in range(nz+1):
            for i in range(nx+1):
                w=0; xd=min(i,nx-i)/nx*W; zd=(1-j/nz)*H
                if j==0: w=1
                elif zd<.285: w=1
                else:
                    a=max(0,1-(zd-.285)/.16); b=max(0,1-(xd-SEAL*.55)/(SEAL*.7)) if xd>SEAL*.55 else 1
                    w=max(a*a*.9,b*b*.95)
                if w>.01: g.add([idx(s,i,j)],w,'REPLACE')
    if frames:
        c=o.modifiers.new('cloth','CLOTH'); st=c.settings
        st.quality=7; st.mass=.12; st.tension_stiffness=40; st.compression_stiffness=30; st.shear_stiffness=18; st.bending_stiffness=.9; st.tension_damping=8; st.compression_damping=8; st.bending_damping=.8
        st.use_pressure=True; st.uniform_pressure_force=press; st.shrink_min=shrink; st.shrink_max=shrink
        st.vertex_group_mass='pin'; st.pin_stiffness=1; c.collision_settings.use_collision=False
        st.effector_weights.gravity=.0
        sc=bpy.context.scene; sc.frame_start=1; sc.frame_end=frames; c.point_cache.frame_end=frames
        for fr in range(1,frames+1): sc.frame_set(fr)
        dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); o.data=me; sc.frame_set(1)
    me=o.data; me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    return o
def weld_seals(o): 
    bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.0025); bm.to_mesh(o.data); bm.free()
def crimp(o):
    """heat-seal ribs on the top band, sides and the zipper ridge"""
    me=o.data
    for vert in me.vertices:
        x,y,z=vert.co; s=-1 if y<=0 else 1; d=0
        if H-.155<z<H-.012: d+=.0022*math.sin(z*2*math.pi/.021)
        if abs(z-(H-.265))<.018: d+=.011*math.cos((z-(H-.265))/.018*math.pi/2)
        vert.co.y+=s*d

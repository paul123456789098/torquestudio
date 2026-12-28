# the open knit at macro scale: real loops of clear nylon, baked as normals plus light coming through from five sides and one from the front
# python3.13 net.py px spp [only]
import bpy, numpy as np, sys, time, os
PX=int(sys.argv[1]); SPP=int(sys.argv[2]); ONLY=sys.argv[3].split(',') if len(sys.argv)>3 else None
OUT='/home/claude/umbra/tex/net/'
src=open('cloth.py').read(); i=src.index('def fibres('); j=src.index("if kind in('mesh','knit'):"); bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; exec(src[i:j])
nw,nc,pw,ph=8,12,.62,.42; W,Hh=nw*pw,nc*ph
P=jersey(nw,nc,pw,ph,d=.085,a=.40,hh=.92,pad=4,res=44)
holes=[(W*(.25+.5*i),Hh*(1/6+1/3*j+(1/6 if i%2 else 0))) for i in range(-2,5) for j in range(-3,7)]; R=.60; n=2.6
for q in P:
    dx=np.zeros(len(q));dy=np.zeros(len(q))
    for hx,hy in holes:
        ex=(q[:,0]-hx)/1.0; ey=(q[:,1]-hy)/1.02; r=np.hypot(ex,ey)+1e-6; m=r<1.5; r2=(r**n+R**n)**(1/n); fall=np.clip((1.5-r)/.9,0,1); fall=fall*fall*(3-2*fall); k=(r2/r-1)*fall; dx+=ex*k*m; dy+=ey*k*m
    q[:,0]+=dx; q[:,1]+=dy
# nothing in a real knit sits quite where it should; the wander repeats with the tile
def wander(q,k=1.):
    X=q[:,0]/W*2*np.pi; Y=q[:,1]/Hh*2*np.pi; q[:,0]+=k*(.021*np.sin(3*X+2*Y+1.3)+.015*np.sin(-5*X+7*Y+4.)+.011*np.sin(9*X-4*Y+.6)); q[:,1]+=k*(.019*np.sin(2*X-3*Y+2.2)+.014*np.sin(7*X+5*Y+.4)+.010*np.sin(-8*X+9*Y+3.)); q[:,2]+=k*(.016*np.sin(4*X+3*Y+.9)+.012*np.sin(-6*X+8*Y+5.))
for q in P: wander(q)
V,F=fibres(P,13,.060,.0172,4.2,wob=.0045,seed=5,sides=9)
# a few filaments have come loose
r=np.random.default_rng(11); L=[]
for i in range(120):
    x0,y0=r.uniform(0,W),r.uniform(0,Hh); 
    if any(np.hypot((x0-hx),(y0-hy))<.72 for hx,hy in holes): continue
    a=r.uniform(0,6.28); n_=60; t=np.linspace(0,1,n_); ln=r.uniform(.7,2.1); cv=r.uniform(-3.2,3.2); an=a+cv*t+.5*np.sin(t*7+r.uniform(0,6)); x=x0+np.cumsum(np.cos(an))/n_*ln; y=y0+np.cumsum(np.sin(an))/n_*ln; z=-.02+r.uniform(.10,.24)*np.sin(np.pi*t)**.8
    if any((np.hypot(x-hx,y-hy)<.63).any() for hx,hy in holes): continue
    for ox in (-W,0,W):
        for oy in (-Hh,0,Hh):
            q=np.stack([x+ox,y+oy,z],-1)
            if q[:,0].max()>-.3 and q[:,0].min()<W+.3 and q[:,1].max()>-.3 and q[:,1].min()<Hh+.3: L.append(q)
V2,F2=fibres(L,1,.0,.0085,0.,wob=0.,seed=7,sides=7); F=np.concatenate([F,F2+len(V)]); V=np.concatenate([V,V2])
print('verts',len(V)); add('net',V,F); ob=[o for o in sc.objects if o.type=='MESH'][0]; ob.data.polygons.foreach_set('use_smooth',np.ones(len(ob.data.polygons),bool)); ob.data.update()
mt=bpy.data.materials.new('nylon'); mt.use_nodes=True; b=mt.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(.985,.985,.985,1); b.inputs['Roughness'].default_value=.10; b.inputs['IOR'].default_value=1.53; b.inputs['Transmission Weight'].default_value=1.; ob.data.materials.clear(); ob.data.materials.append(mt)
cam=bpy.data.cameras.new('c'); cam.type='ORTHO'; cam.ortho_scale=max(W,Hh); co=bpy.data.objects.new('c',cam); co.location=(W/2,Hh/2,5); sc.collection.objects.link(co); sc.camera=co; cam.clip_end=20
sc.render.resolution_x=int(round(PX*W/Hh)); sc.render.resolution_y=PX; sc.render.engine='CYCLES'; c=sc.cycles; c.device='CPU'; c.samples=SPP; c.use_adaptive_sampling=True; c.adaptive_threshold=.02; c.max_bounces=14; c.transmission_bounces=14; c.glossy_bounces=4; c.diffuse_bounces=2; c.caustics_refractive=True; c.caustics_reflective=True; c.blur_glossy=.0; sc.render.film_transparent=True
vl=sc.view_layers[0]; vl.use_pass_normal=True; vl.use_pass_z=True; vl.use_pass_ambient_occlusion=True; vl.cycles.denoising_store_passes=True
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.light_settings.distance=.6
nt=w.node_tree; bg=nt.nodes['Background']; tc=nt.nodes.new('ShaderNodeTexCoord'); dt=nt.nodes.new('ShaderNodeVectorMath'); dt.operation='DOT_PRODUCT'; nt.links.new(tc.outputs['Generated'],dt.inputs[0]); ma=nt.nodes.new('ShaderNodeMath'); ma.operation='MULTIPLY_ADD'; nt.links.new(dt.outputs['Value'],ma.inputs[0]); ex=nt.nodes.new('ShaderNodeMath'); ex.operation='EXPONENT'; nt.links.new(ma.outputs[0],ex.inputs[0]); nt.links.new(ex.outputs[0],bg.inputs['Strength']); bg.inputs['Color'].default_value=(1,1,1,1); w.cycles.sampling_method='MANUAL'; w.cycles.sample_map_resolution=512
def sky(d,wide):
    d=np.array(d,float); d/=np.linalg.norm(d); dt.inputs[1].default_value=d; ma.inputs[1].default_value=wide; ma.inputs[2].default_value=-wide
sc.render.image_settings.media_type='MULTI_LAYER_IMAGE'; sc.render.image_settings.file_format='OPEN_EXR_MULTILAYER'; sc.render.image_settings.color_depth='16'; sc.view_settings.view_transform='Raw' if 'Raw' in [v.name for v in sc.view_settings.bl_rna.properties['view_transform'].enum_items] else sc.view_settings.view_transform
c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'
S={'t0':((0,0,-1),7.),'xp':((.80,0,-.60),9.),'xn':((-.80,0,-.60),9.),'yp':((0,.80,-.60),9.),'yn':((0,-.80,-.60),9.),'fr':((-.70,.28,.62),14.)}
for k,(d,wide) in S.items():
    if ONLY and k not in ONLY: continue
    sky(d,wide); sc.render.filepath=OUT+k+'.exr'; t=time.time(); bpy.ops.render.render(write_still=True); print(k,'%.0fs'%(time.time()-t),flush=True)

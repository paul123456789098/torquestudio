# camera, sun, sky, rendering: the same for every set
import bpy, math, os, sys, time, json, numpy as np
from mathutils import Matrix, Vector
GPU = False
def reset(gpu=None):
    global GPU; bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; s.render.engine = 'CYCLES'; GPU = gpu if gpu is not None else sys.platform == 'darwin'
    if GPU: import cgpu; cgpu.enable(256)
    else: s.cycles.device = 'CPU'
    s.unit_settings.system = 'METRIC'; return s
def sky(elev=5., az=66., strength=1., sun=4.2, sunc=(1., .62, .34), size=.53, air=1., dust=1.6, ozone=1.6, disc=False, env=None, rot=0., alt=200.): # az: degrees to the right of +y
    s = bpy.context.scene; w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True; n, l = w.node_tree.nodes, w.node_tree.links; bg = n['Background']
    if env: e = n.new('ShaderNodeTexEnvironment'); e.image = bpy.data.images.load(env); m = n.new('ShaderNodeMapping'); c = n.new('ShaderNodeTexCoord'); m.inputs['Rotation'].default_value = (0, 0, math.radians(rot)); l.new(c.outputs['Generated'], m.inputs[0]); l.new(m.outputs[0], e.inputs[0]); l.new(e.outputs[0], bg.inputs[0])
    else: k = n.new('ShaderNodeTexSky'); k.sky_type = 'MULTIPLE_SCATTERING'; k.sun_disc = disc; k.sun_elevation = math.radians(elev); k.sun_rotation = math.radians(az); k.air_density = air; k.aerosol_density = dust; k.ozone_density = ozone; k.altitude = alt; l.new(k.outputs[0], bg.inputs[0])
    bg.inputs[1].default_value = strength; L = bpy.data.lights.new('sun', 'SUN'); L.energy = sun; L.color = sunc; L.angle = math.radians(size); o = bpy.data.objects.new('sun', L); a, e = math.radians(az), math.radians(elev); d = Vector((math.sin(a) * math.cos(e), math.cos(a) * math.cos(e), math.sin(e))); o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); s.collection.objects.link(o); return o, d
def camera(pos, look, lens=40., roll=0., shift=(0, 0), fstop=None, focus=None, up=None):
    s = bpy.context.scene; c = bpy.data.cameras.new('cam'); c.lens = lens; c.sensor_width = 36; c.shift_x, c.shift_y = shift; c.clip_end = 1e5; o = bpy.data.objects.new('cam', c); p, q = Vector(pos), Vector(look); d = (q - p).normalized(); o.matrix_world = Matrix.Translation(p) @ d.to_track_quat('-Z', 'Y').to_matrix().to_4x4() @ Matrix.Rotation(math.radians(roll), 4, 'Z'); s.collection.objects.link(o); s.camera = o
    if fstop: c.dof.use_dof = True; c.dof.aperture_fstop = fstop; c.dof.focus_distance = focus or (q - p).length; c.dof.aperture_blades = 9
    return o
def settings(w, h, spp=64, bounces=6, denoise=True, transparent=False, clampi=6., adapt=.0, exr=None, passes=False, groups=None):
    s = bpy.context.scene; r = s.render; r.resolution_x, r.resolution_y, r.resolution_percentage = w, h, 100; c = s.cycles; c.samples = spp; c.use_adaptive_sampling = adapt > 0; c.adaptive_threshold = adapt or .01; c.max_bounces = bounces; c.diffuse_bounces = min(4, bounces); c.glossy_bounces = min(4, bounces); c.transmission_bounces = min(8, bounces + 2); c.transparent_max_bounces = 12; c.sample_clamp_indirect = clampi; c.caustics_reflective = c.caustics_refractive = False; c.use_denoising = denoise; c.denoiser = 'OPENIMAGEDENOISE'; c.denoising_input_passes = 'RGB_ALBEDO_NORMAL'; r.film_transparent = transparent; c.pixel_filter_type = 'BLACKMAN_HARRIS'; c.filter_width = 1.4; s.view_settings.view_transform = 'AgX'; s.view_settings.look = 'None'; r.use_persistent_data = True
    if GPU and hasattr(c, 'denoising_use_gpu'): c.denoising_use_gpu = True
def shoot(path, view=True):
    s = bpy.context.scene; s.render.filepath = path; f = s.render.image_settings; f.file_format = 'PNG' if path.endswith('.png') else 'OPEN_EXR'; 
    if path.endswith('.exr'): f.color_depth = '16'; f.color_mode = 'RGBA'; f.exr_codec = 'DWAA'
    t = time.time(); bpy.ops.render.render(write_still=True); print('SHOT', os.path.basename(path), round(time.time() - t, 1), 's', flush=True)
# ---------------------------------------------------------------- light by light: every group of lamps in its own layer, plus what the lab needs to clean it
def group(name, obs):
    vl = bpy.context.view_layer
    if name not in [l.name for l in vl.lightgroups]: vl.lightgroups.add(name=name)
    for o in obs: o.lightgroup = name
def multi(path, spp=None, z=True):
    """path without extension -> path.exr with Combined_<group> and denoising layers, path_z.exr with sharp distances and ids"""
    s = bpy.context.scene; vl = bpy.context.view_layer; c = s.cycles; f = s.render.image_settings
    if spp: c.samples = spp
    c.use_denoising = False; vl.cycles.denoising_store_passes = True; f.media_type = 'MULTI_LAYER_IMAGE'; f.file_format = 'OPEN_EXR_MULTILAYER'; f.color_depth = '16'; f.exr_codec = 'DWAA'; s.render.filepath = path + '.exr'; t = time.time(); bpy.ops.render.render(write_still=True); print('MULTI', os.path.basename(path), round(time.time() - t, 1), 's', flush=True)
    if z: dist(path + '_z')
def dist(path): # distances: one clean ray per pixel, no lens blur
    s = bpy.context.scene; vl = bpy.context.view_layer; c = s.cycles; f = s.render.image_settings; cam = s.camera.data; k = (cam.dof.use_dof, c.samples, c.filter_width, c.pixel_filter_type, c.max_bounces, vl.cycles.denoising_store_passes); g = [l.name for l in vl.lightgroups]; cam.dof.use_dof = False; c.samples = 1; c.pixel_filter_type = 'BOX'; c.filter_width = .01; c.max_bounces = 0; vl.cycles.denoising_store_passes = False; vl.use_pass_z = True; vl.use_pass_object_index = True; c.use_denoising = False; f.media_type = 'MULTI_LAYER_IMAGE'; f.file_format = 'OPEN_EXR_MULTILAYER'; f.color_depth = '32'; f.exr_codec = 'ZIP'; back = []
    for m in bpy.data.materials: # panes count as solid here
        if m.name.startswith('glass') and m.node_tree: o = [n for n in m.node_tree.nodes if n.type == 'OUTPUT_MATERIAL'][0]; q = o.inputs[0].links[0].from_socket; df = m.node_tree.nodes.new('ShaderNodeBsdfDiffuse'); m.node_tree.links.new(df.outputs[0], o.inputs[0]); back.append((m, q, o))
    s.render.filepath = path + '.exr'; t = time.time(); bpy.ops.render.render(write_still=True); [m.node_tree.links.new(q, o.inputs[0]) for m, q, o in back]; print('DIST', os.path.basename(path), round(time.time() - t, 1), 's', flush=True); cam.dof.use_dof, c.samples, c.filter_width, c.pixel_filter_type, c.max_bounces, vl.cycles.denoising_store_passes = k; vl.use_pass_z = False; vl.use_pass_object_index = False
def note(path, **k): # camera and everything else the page has to know
    s = bpy.context.scene; c = s.camera; json.dump(dict(cam=[list(r) for r in c.matrix_world], lens=c.data.lens, sensor=c.data.sensor_width, shift=[c.data.shift_x, c.data.shift_y], w=s.render.resolution_x, h=s.render.resolution_y, **k), open(path + '.json', 'w'))

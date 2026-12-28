import os,sys; sys.path.insert(0,'/home/claude/og/bl'); os.environ['OG_ROOT']='/home/claude/og/bl'; os.environ['OG_OUT']='/home/claude/og/out'
from kit import *
W,H=512,256; NU,NV,NE=64,64,8; lut=np.zeros((NE,NV,NU,3),np.float32)
for k in range(NE):
    el=max(90*(k/(NE-1))**2,.6); reset(); sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.cycles.device='CPU'; sc.cycles.samples=4; sky(0,min(el,89.5),.085)     # sun toward +z of the site = -Y in Blender
    c=bpy.data.cameras.new('c'); c.type='PANO'
    try: c.panorama_type='EQUIRECTANGULAR'
    except Exception: c.cycles.panorama_type='EQUIRECTANGULAR'
    o=link(bpy.data.objects.new('c',c)); o.rotation_euler=(math.pi/2,0,0); sc.camera=o; sc.render.resolution_x=W; sc.render.resolution_y=H; sc.render.resolution_percentage=100; sc.render.image_settings.file_format='OPEN_EXR'; sc.render.image_settings.color_depth='32'; sc.view_settings.view_transform='Raw'; sc.cycles.use_denoising=False; sc.render.filepath='/home/claude/og/out/sky.exr'; bpy.ops.render.render(write_still=True)
    im=bpy.data.images.load('/home/claude/og/out/sky.exr',check_existing=False); a=np.array(im.pixels[:],np.float32).reshape(H,W,4)[...,:3]     # bottom row first; centre looks along +Y
    for j in range(NV):
        y=(j/(NV-1))**2; e=math.asin(min(y,1)); row=min(max((e/math.pi+.5)*H-.5,H/2),H-1); r0=int(row); fr=row-r0; r1=min(r0+1,H-1)
        for i in range(NU):
            ph=i/(NU-1)*math.pi            # angle from the sun; the sun is along -Y, i.e. at the edge of the panorama
            u=((math.pi-ph)/(2*math.pi)+.5)*W-.5; c0=int(math.floor(u)); fu=u-c0; A=a[r0,c0%W]*(1-fu)+a[r0,(c0+1)%W]*fu; B=a[r1,c0%W]*(1-fu)+a[r1,(c0+1)%W]*fu; lut[k,j,i]=A*(1-fr)+B*fr
    print('sky',round(el,1),'zenith',lut[k,-1,0],'horizon sun/anti',lut[k,2,0],lut[k,2,-1])
np.save('/home/claude/og/out/sky.npy',lut.astype(np.float16))

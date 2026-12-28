# counter where the pack is made. run_ring(mode,out,scale,spp)
import sys, os
D=os.environ.get('OPDIR') or os.path.expanduser('~/claude-blend/assets/re_opply'); sys.path.insert(0,D)
import scene as SC
from scene import *
RD,RZ=4.63,1.70; RB,RT_=-.45,-.11; RW,RH=3600,1820
def sweep(mat):
    # counter top, long soft bend, wall; front edge rounded, front panel goes down
    pr=[(-.85,-3.2),(-.85,-.05)]; n=10
    for i in range(1,n+1): a=math.pi/2*i/n; pr.append((-.85+.05*(1-math.cos(a)),-.05+.05*math.sin(a)))
    pr+=[(y,0) for y in (-.6,-.3,0,.4,.9,1.5)]; R0=2.6; y0=1.9; m=40
    for i in range(m+1): a=math.pi/2*i/m; pr.append((y0+R0*math.sin(a),R0*(1-math.cos(a))))
    pr+=[(y0+R0,3.6),(y0+R0,9)]
    X=[-14+28*i/8 for i in range(9)]; v=[(x,y,z) for (y,z) in pr for x in X]; f=[]; k=len(X)
    for j in range(len(pr)-1):
        for i in range(k-1): f.append((j*k+i,j*k+i+1,(j+1)*k+i+1,(j+1)*k+i))
    return mesh_obj('sweep',v,f,None,True,mat)
def m_lacquer():
    m,t=mat('lacquer',col('#1D0F66'),.30); t.set(Specular_IOR_Level=.45); k=timg(t,'marks.png',False,.42,'Object',True); t.l(rng_(t,k.outputs[0],.26,.40),t.b.inputs['Roughness']); return m
def rlights(cam=False):
    V=(.42,.10,1.0); T=(.05,.82,.88); L=[]
    L.append(area('key',(-2.5,-2.3,4.2),(0,0,.5),(2.0,1.3),170,(1,.95,.98),cam))
    L.append(area('strip',(2.5,-1.5,2.1),(0,0,.5),(.30,2.7),70,(1,.96,1),cam))
    L.append(area('kickT',(3.0,1.0,.9),(0,0,.45),(.5,2.4),95,T,cam))
    L.append(area('kickV',(-3.0,.9,.9),(0,0,.45),(.5,2.4),110,V,cam))
    L.append(area('wall',(.2,2.3,3.9),(0.1,4.4,.9),(2.6,.3),95,V,cam))
    L.append(area('wallT',(3.6,2.6,2.6),(2.7,4.4,.7),(.4,1.6),14,T,cam))
    L.append(area('front',(.2,-5.6,1.4),(0,0,.4),(3.0,.6),22,(1,.95,1),cam))
    return L
def ringmesh(R=.565,r=.092,a0=math.radians(68),span=math.radians(304),n=220,m=48):
    v=[];f=[];uv=[]; 
    def tube(a,cx=0): return [(math.sin(a)*(R+r*math.cos(b)),-math.cos(a)*(R+r*math.cos(b)),r*math.sin(b)) for b in [2*math.pi*j/m for j in range(m)]]
    rows=[]; cap=12
    for i in range(cap): t=math.pi/2*(1-i/cap); rows.append((a0,-math.sin(t)*r,math.cos(t)))
    for i in range(n+1): rows.append((a0+span*i/n,0,1))
    for i in range(1,cap+1): t=math.pi/2*i/cap; rows.append((a0+span,math.sin(t)*r,math.cos(t)))
    for (a,off,s) in rows:
        tx,ty=math.cos(a),math.sin(a)
        for j in range(m): b=2*math.pi*j/m; q=R+r*s*math.cos(b); v.append((math.sin(a)*q+tx*off,-math.cos(a)*q+ty*off,r*s*math.sin(b)))
    for i in range(len(rows)-1):
        for j in range(m): j2=(j+1)%m; f.append((i*m+j,(i+1)*m+j,(i+1)*m+j2,i*m+j2)); uv+=[(i/len(rows),j/m),((i+1)/len(rows),j/m),((i+1)/len(rows),(j+1)/m),(i/len(rows),(j+1)/m)]
    return mesh_obj('ring',v,f,uv)
def m_ring():
    m,t=mat('brain',(1,1,1,1),.22); t.set(Coat_Weight=1.0,Coat_Roughness=.03,Coat_IOR=1.6); u=t.n('ShaderNodeUVMap'); s=t.n('ShaderNodeSeparateXYZ'); t.l(u.outputs[0],s.inputs[0]); r=t.n('ShaderNodeValToRGB'); t.l(s.outputs[0],r.inputs[0]); e=r.color_ramp.elements; e[0].position=0; e[0].color=col('#16C9D4'); e[1].position=1; e[1].color=col('#4A12F0'); x=e.new(.30); x.color=col('#2F6BFF'); x=e.new(.62); x.color=col('#5A1CFF'); t.l(r.outputs[0],t.b.inputs['Base Color']); return m
def run_ring(mode,out,scale=1,spp=256,gpu=True):
    reset(); s=cycles(spp,int(RW*scale),int(RH*scale),gpu=gpu,bounces=14); world((.006,.003,.018),1); sw=sweep(m_lacquer()); rlights(mode=='pano')
    c=camera((0,-RD,RZ),(0,0,RZ),50); W=(RT_-RB)*RW/RH; c.data.sensor_fit='HORIZONTAL'; c.data.lens=36/W; c.data.shift_x=-.04*(RT_-RB)*1512/827/W; c.data.shift_y=(RB+RT_)/2/W
    J=[]
    if mode in('ref','bgJ'): J=jar_parts(256,'print_jar.png')
    if mode=='ref': g=ringmesh(); g.data.materials.append(m_ring()); g.location.z=.62
    if mode=='bgJ':
        for o in J: o.visible_camera=False; o.visible_glossy=False
    if mode=='pano':
        c.location=(0,0,.52); c.rotation_euler=(math.pi/2,0,0); c.data.type='PANO'; c.data.panorama_type='EQUIRECTANGULAR'; c.data.shift_x=c.data.shift_y=0; s.render.resolution_x=int(4096*scale); s.render.resolution_y=int(2048*scale); s.render.image_settings.file_format='OPEN_EXR'; s.render.image_settings.color_depth='16'; s.render.image_settings.exr_codec='DWAA'
    else: s.view_settings.view_transform='Khronos PBR Neutral'
    render(out)

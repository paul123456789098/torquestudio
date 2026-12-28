from oplib import *
def fixture(back_y=2.35,front_y=-1.55,top_z=3.95,x0=-9,x1=9,pal=None,seam=2.2):
    """gondola bay: perforated back, folded steel shelves, price rail, led strips"""
    P={}
    steel,t=mat('steel',col('#2B1467'),.46); P['steel']=steel
    nz=t.n('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=260; nz.inputs['Detail'].default_value=2; bp=t.n('ShaderNodeBump'); bp.inputs['Strength'].default_value=.10; bp.inputs['Distance'].default_value=.002; t.l(nz.outputs[0],bp.inputs['Height']); t.l(bp.outputs[0],t.b.inputs['Normal'])
    tc=t.n('ShaderNodeTexCoord'); t.l(tc.outputs['Object'],nz.inputs['Vector'])
    n2=t.n('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=1.7; n2.inputs['Detail'].default_value=7; n2.inputs['Roughness'].default_value=.65; t.l(tc.outputs['Object'],n2.inputs['Vector'])
    mr=t.n('ShaderNodeMapRange'); mr.inputs['To Min'].default_value=.34; mr.inputs['To Max'].default_value=.60; t.l(n2.outputs[0],mr.inputs['Value']); t.l(mr.outputs[0],t.b.inputs['Roughness'])
    objs=[]
    # back panels: satin steel sheets with folded seams
    W=6.0; k=int((x1-x0)/W)+1
    for i in range(k):
        o=rbox('back',(W-.012,.05,top_z+2.2),.010,steel,(x0+W*(i+.5)+seam,back_y+.025,top_z/2-.3)); objs.append(o)
    bpy.ops.mesh.primitive_plane_add(size=1,location=(0,back_y+.10,1.5),rotation=(math.pi/2,0,0)); b=bpy.context.object; b.scale=(40,14,1); mm,_=mat('void',(.004,.003,.010,1),.9); b.data.materials.append(mm); objs.append(b)
    for z in (0,top_z):
        s=rbox('shelf',(x1-x0,back_y-front_y,.05),.012,steel,(0,(back_y+front_y)/2,z-.025)); objs.append(s)
        lip=rbox('lip',(x1-x0,.05,.34),.016,steel,(0,front_y+.02,z-.17)); objs.append(lip)
    # slotted uprights
    # price rail: tilted channel with clear cover
    al,ta=mat('alu',(.62,.62,.68,1),.34,1.0); P['alu']=al
    for z in (0,top_z):
        r=rbox('rail',(x1-x0,.035,.40),.008,al,(0,front_y-.045,z-.20)); r.rotation_euler.x=math.radians(-11); objs.append(r)
        for dz in (.19,-.19):
            c=rbox('railedge',(x1-x0,.06,.026),.010,al,(0,front_y-.062-(.037 if dz>0 else -.037),z-.20+dz)); c.rotation_euler.x=math.radians(-11); objs.append(c)
    # led strip under the upper shelf
    led,tl=mat('led',(1,1,1,1),.5); tl.b.inputs['Emission Color'].default_value=(1,.93,.98,1); tl.b.inputs['Emission Strength'].default_value=16
    st=rbox('led',(x1-x0,.10,.02),.004,led,(0,front_y+.22,top_z-.062)); objs.append(st); P['led']=led
    hs=rbox('ledhouse',(x1-x0,.20,.05),.010,al,(0,front_y+.22,top_z-.066)); hs.location.z=top_z-.045; objs.append(hs)
    return objs,P
def tag(w=.62,h=.36,name='tag'):
    """electronic shelf label: bezel, e-paper"""
    wht,_=mat('tagbody',(.80,.80,.86,1),.42); ep,t=mat('epaper',(.72,.72,.74,1),.6)
    b=rbox(name,(w,.05,h),.018,wht); s=rbox(name+'_scr',(w-.09,.006,h-.09),.004,ep,(0,-.026,0)); s.parent=b; return b,s

def riser(x0,x1,y0,y1,h,steel):
    a=rbox('riser',(x1-x0,y1-y0,.05),.012,steel,((x0+x1)/2,(y0+y1)/2,h-.025)); b=rbox('riserf',(x1-x0,.04,h-.03),.010,steel,((x0+x1)/2,y0+.03,(h-.03)/2)); return [a,b]

from oplib import *
HERE=os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else ''
TEX=None
def texdir(d): 
    global TEX; TEX=d
def img(p,srgb=False):
    k=os.path.join(TEX,p); im=bpy.data.images.get(p) or bpy.data.images.load(k); im.name=p; im.colorspace_settings.name='sRGB' if srgb else 'Non-Color'; return im
def timg(t,p,srgb=False,scale=None,coord='UV',box=False,ext='REPEAT'):
    n=t.n('ShaderNodeTexImage'); n.image=img(p,srgb); n.interpolation='Cubic'; n.extension=ext
    tc=t.n('ShaderNodeTexCoord'); mp=t.n('ShaderNodeMapping')
    if scale: mp.inputs['Scale'].default_value=scale if hasattr(scale,'__len__') else (scale,)*3
    t.l(tc.outputs[coord],mp.inputs['Vector']); t.l(mp.outputs[0],n.inputs['Vector'])
    if box: n.projection='BOX'; n.projection_blend=.25
    return n
def nmap(t,tex,strength,uv='UVMap'):
    n=t.n('ShaderNodeNormalMap'); n.inputs['Strength'].default_value=strength; t.l(tex.outputs[0],n.inputs['Color']); return n
def bump(t,h,strength,dist): 
    b=t.n('ShaderNodeBump'); b.inputs['Strength'].default_value=strength; b.inputs['Distance'].default_value=dist; t.l(h,b.inputs['Height']); return b
def rng_(t,v,a,b,lo=0,hi=1):
    m=t.n('ShaderNodeMapRange'); m.inputs['From Min'].default_value=lo; m.inputs['From Max'].default_value=hi; m.inputs['To Min'].default_value=a; m.inputs['To Max'].default_value=b; t.l(v,m.inputs['Value']); return m.outputs[0]
def m_glass():
    m,t=mat('glass',(1,1,1,1),.015); t.set(Transmission_Weight=1,IOR=1.52)
    k=timg(t,'marks.png',False,1.1,'Object',True); t.l(rng_(t,k.outputs[0],.012,.10),t.b.inputs['Roughness'])
    nz=t.n('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=5; nz.inputs['Detail'].default_value=1; tc=t.n('ShaderNodeTexCoord'); t.l(tc.outputs['Object'],nz.inputs['Vector']); b=bump(t,nz.outputs[0],.16,.02); t.l(b.outputs[0],t.b.inputs['Normal']); return m
def m_spread():
    m,t=mat('spread',(.070,.0235,.0085,1),.36); t.set(Coat_Weight=.35,Coat_Roughness=.12,Subsurface_Weight=.0)
    n=timg(t,'spread_n.png',False,(3,1.2,1)); t.l(nmap(t,n,.35).outputs[0],t.b.inputs['Normal'])
    nz=t.n('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=3; nz.inputs['Detail'].default_value=4; tc=t.n('ShaderNodeTexCoord'); t.l(tc.outputs['Object'],nz.inputs['Vector'])
    r=t.n('ShaderNodeMix'); r.data_type='RGBA'; r.inputs['A'].default_value=(.058,.019,.007,1); r.inputs['B'].default_value=(.088,.031,.012,1); t.l(nz.outputs[0],r.inputs['Factor']); t.l(r.outputs['Result'],t.b.inputs['Base Color']); return m
def m_label(p='print_jar.png'):
    m,t=mat('label',(1,1,1,1),.5); i=timg(t,p,True,ext='EXTEND'); t.l(i.outputs[0],t.b.inputs['Base Color'])
    n=timg(t,'paper_n.png',False,(9,2.05,1)); t.l(nmap(t,n,.55).outputs[0],t.b.inputs['Normal']); r=timg(t,'paper_r.png',False,(9,2.05,1)); t.l(rng_(t,r.outputs[0],.40,.60),t.b.inputs['Roughness']); t.set(Specular_IOR_Level=.42); return m
def m_lid(c='#5A22E8'):
    m,t=mat('lid',col(c),.24); t.set(Coat_Weight=.55,Coat_Roughness=.05,Metallic=.0)
    k=timg(t,'marks.png',False,1.4,'Object',True); t.l(rng_(t,k.outputs[0],.17,.36),t.b.inputs['Roughness']); t.l(rng_(t,k.outputs[0],.03,.17),t.b.inputs['Coat Roughness'])
    n=timg(t,'powder_n.png',False,2.2,'Object',True); nn=nmap(t,n,.05); t.l(nn.outputs[0],t.b.inputs['Normal']); return m
def m_steel(c='#2E1070',lo=.30,hi=.50,name='steel'):
    m,t=mat(name,col(c),.46); n=timg(t,'powder_n.png',False,2.6,'Object',True); bv=t.n('ShaderNodeBevel'); bv.samples=4; bv.inputs['Radius'].default_value=.01
    # box mapped tangent normals are not oriented, so use the grey level as a height instead
    sp=t.n('ShaderNodeSeparateColor'); t.l(n.outputs[0],sp.inputs[0]); b=bump(t,sp.outputs[0],.22,.004); t.l(b.outputs[0],t.b.inputs['Normal'])
    k=timg(t,'marks.png',False,.33,'Object',True); t.l(rng_(t,k.outputs[0],lo,hi),t.b.inputs['Roughness']); return m
def m_card(p):
    m,t=mat('card_'+p,(1,1,1,1),.42); i=timg(t,p,True,ext='EXTEND'); t.l(i.outputs[0],t.b.inputs['Base Color']); n=timg(t,'paper_n.png',False,2.4); t.l(nmap(t,n,.22).outputs[0],t.b.inputs['Normal']); k=timg(t,'marks.png',False,.9); t.l(rng_(t,k.outputs[0],.36,.55),t.b.inputs['Roughness']); return m
def m_paper(p):
    m,t=mat('wrap_'+p,(1,1,1,1),.55); i=timg(t,p,True,ext='EXTEND'); t.l(i.outputs[0],t.b.inputs['Base Color']); n=timg(t,'paper_n.png',False,(2.2,4.6,1)); t.l(nmap(t,n,.55).outputs[0],t.b.inputs['Normal']); return m
def m_film(p):
    m,t=mat('film_'+p,(1,1,1,1),.36); i=timg(t,p,True,ext='EXTEND'); t.l(i.outputs[0],t.b.inputs['Base Color']); k=timg(t,'marks.png',False,.8); t.l(rng_(t,k.outputs[0],.30,.46),t.b.inputs['Roughness']); n=timg(t,'powder_n.png',False,2.2); t.l(nmap(t,n,.06).outputs[0],t.b.inputs['Normal']); t.set(Sheen_Weight=.12,Sheen_Roughness=.4); return m

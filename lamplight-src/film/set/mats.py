# materials of the street: texture driven, spec/gloss turned into metal/rough
import bpy,json,os
TD=None
def img(n,nc=False,sfx=''):
    p=TD+n+sfx+'.jpg'
    if not os.path.exists(p): return None
    k=os.path.basename(p); im=bpy.data.images.get(k) or bpy.data.images.load(p); im.name=k; im.colorspace_settings.name='Non-Color' if nc else 'sRGB'; return im
def build(M):
    d=json.loads(M['ll']); M.use_nodes=True; nt=M.node_tree; N=nt.nodes; L=nt.links; N.clear(); o=N.new('ShaderNodeOutputMaterial'); b=N.new('ShaderNodeBsdfPrincipled'); L.new(b.outputs[0],o.inputs[0]); nm=M.name.lower()
    b.inputs['Roughness'].default_value=max(.05,min(1,d['r']))
    def tex(i): t=N.new('ShaderNodeTexImage'); t.image=i; return t
    c=img(d['col']) if 'col' in d else None
    if c:
        t=tex(c); L.new(t.outputs[0],b.inputs['Base Color'])
        al=img(d['col'],True,'__a')
        if al and d['am']!='OPAQUE' or (al and any(q in nm for q in('leaf','leaves','foliage','flower','ivy','plant','curtain','courtain','mesh','decal','grid','buxus'))):
            a=tex(al); L.new(a.outputs[0],b.inputs['Alpha'])
    else: b.inputs['Base Color'].default_value=(*d['bc'][:3],1)
    if 'nor' in d:
        i=img(d['nor'],True)
        if i: t=tex(i); q=N.new('ShaderNodeNormalMap'); L.new(t.outputs[0],q.inputs['Color']); L.new(q.outputs[0],b.inputs['Normal'])
        ga=img(d['nor'],True,'__a')
        if ga: t=tex(ga); inv=N.new('ShaderNodeMath'); inv.operation='SUBTRACT'; inv.inputs[0].default_value=1; L.new(t.outputs[0],inv.inputs[1]); L.new(inv.outputs[0],b.inputs['Roughness'])
        else: b.inputs['Roughness'].default_value=.6
    if d['tr']>0 or 'glass' in nm and 'mesh' not in nm: b.inputs['Transmission Weight'].default_value=1; b.inputs['Roughness'].default_value=.03; b.inputs['IOR'].default_value=1.45; b.inputs['Base Color'].default_value=(1,1,1,1); [L.remove(l) for l in list(b.inputs['Base Color'].links)]
    if any(q in nm for q in('metal','bronze','chrome','fixtures','streetpivot','chains')) and 'roofing' not in nm: b.inputs['Metallic'].default_value=.85
    if 'emi' in d or max(d['em'])>0:
        e=img(d['emi']) if 'emi' in d else None
        if e: L.new(tex(e).outputs[0],b.inputs['Emission Color'])
        else: b.inputs['Emission Color'].default_value=(*d['em'],1)
        b.inputs['Emission Strength'].default_value=4
    return b
def all(td):
    global TD; TD=td
    for M in bpy.data.materials:
        if 'll' in M: build(M)

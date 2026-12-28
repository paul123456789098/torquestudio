import os; exec(compile(open(os.path.expanduser('~/claude-blend/assets/re_clover/cap.py')).read(),'cap','exec'))
RES=int(os.environ.get('SR','2048')); SUB=int(os.environ.get('SS','9')); sc=reset(RES,24,2.4)
bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=SUB,radius=1); o=bpy.context.object; o.scale=(1.0,.86,.52); bpy.ops.object.transform_apply(scale=True)
def d1(n,p,nor):   # big form: a lumpy nodule with a few planar breaks
    w=n.vec('ADD',p,n.scale(n('ShaderNodeTexNoise',{'Vector':p,'Scale':1.3,'Detail':2.},1),.35))
    a=n.math('SUBTRACT',n.noise(p,1.15,2,.5),.5); b=n.math('SUBTRACT',n.vor(w,1.9,'SMOOTH_F1',smooth=.35),.42); return n.scale(nor,n.math('ADD',n.math('MULTIPLY',a,.62),n.math('MULTIPLY',b,-.26)))
def d2(n,p,nor):   # knobs and pits of the rind
    w=n.vec('ADD',p,n.scale(n('ShaderNodeTexNoise',{'Vector':p,'Scale':3.,'Detail':3.},1),.14))
    k=n.math('SUBTRACT',.38,n.vor(w,5.2,'SMOOTH_F1',smooth=.22)); k2=n.math('SUBTRACT',.36,n.vor(w,12.5,'SMOOTH_F1',smooth=.18)); r=n.math('SUBTRACT',n.noise(w,4.2,9,.62,2.1,.6),.5)
    pit=n.map(n.vor(n.vec('ADD',w,(3.1,1.7,.4)),7.5,'F1'),.02,.24,-1.,0.); s=n.math('ADD',n.math('ADD',n.math('MULTIPLY',k,.115),n.math('MULTIPLY',k2,.052)),n.math('ADD',n.math('MULTIPLY',r,.115),n.math('MULTIPLY',pit,.036))); return n.scale(nor,s)
def d3(n,p,nor):   # grain, fine cracks
    w=n.vec('ADD',p,n.scale(n('ShaderNodeTexNoise',{'Vector':p,'Scale':9.,'Detail':4.},1),.05))
    g=n.math('SUBTRACT',n.noise(w,26.,8,.66),.5); c=n.vor(w,6.4,'DISTANCE_TO_EDGE'); cr=n.map(c,0.,.028,-1.,0.); f=n.math('SUBTRACT',n.vor(p,62.,'F1'),.4); sp=n.math('SUBTRACT',n.noise(p,95.,3,.6),.5)
    return n.scale(nor,n.math('ADD',n.math('ADD',n.math('MULTIPLY',g,.034),n.math('MULTIPLY',cr,.015)),n.math('ADD',n.math('MULTIPLY',f,.0075),n.math('MULTIPLY',sp,.0065))))
for d in(d1,d2,d3): gn(o,d)
bpy.ops.object.shade_smooth(); dg=bpy.context.evaluated_depsgraph_get(); print('verts',len(o.evaluated_get(dg).data.vertices))
def alb(n):
    g=n('ShaderNodeNewGeometry',None,None); p=g.outputs['Position']; pt=g.outputs['Pointiness']; a=ao(n,.10); a2=ao(n,.35)
    w=n.vec('ADD',p,n.scale(n('ShaderNodeTexNoise',{'Vector':p,'Scale':4.,'Detail':5.},1),.20))
    base=n.ramp(n.noise(w,3.1,8,.6),[(.30,(.30,.285,.265)),(.46,(.445,.425,.395)),(.60,(.56,.54,.505)),(.78,(.66,.645,.615))]); base=n.mix(n.map(n.noise(w,1.7,6,.6),.52,.72),base,(.43,.355,.27)); base=n.mix(n.map(n.noise(w,9.,8,.7),.60,.74),base,(.72,.715,.70)); base=n.mix(n.map(n.noise(p,44.,4,.7),.60,.72),base,(.20,.19,.18))
    base=n.mix(n.map(a,.30,.92,.72,0.),base,(.13,.118,.105)); base=n.mix(n.map(pt,.505,.56,0.,.62),base,(.80,.785,.76)); return n.mix(1.,base,n.ramp(a2,[(0.,(.62,.62,.62)),(.8,(1,1,1))]),'MULTIPLY')
def use(m): 
    def f(): o.data.materials.clear(); o.data.materials.append(m)
    return f
c=shoot('st_a',use(emis('a',alb)),48); n=shoot('st_n',use(emis('n',geo_normal)),24); z=shoot('st_z',use(emis('z',geo_height)),12); q=shoot('st_o',use(emis('o',lambda n:n('ShaderNodeCombineXYZ',{0:ao(n,.08,24),1:ao(n,.45,24),2:0.}))),64)
al=c[...,3:4]; save16('stone',np.concatenate([c[...,:3]/np.maximum(al,1e-3),n[...,:3]/np.maximum(n[...,3:4],1e-3),z[...,:1]/np.maximum(z[...,3:4],1e-3),al,q[...,:2]/np.maximum(q[...,3:4],1e-3)],-1)); print('STONE ok',z[...,0].max())

# the first plate of the casting shot: the ground slab under a layer of its own powder
import sys,os; BASE=os.environ.get('CLB') or (os.path.expanduser('~/claude-blend/assets/re_clover/film') if sys.platform=='darwin' else '/home/claude/film'); sys.path.insert(0,BASE)
exec(compile(open(BASE+'/t4b.py').read().split('A0=dict(A)')[0],'t4b','exec'))
def powder():
    q=np.load(BASE+'/data/'+A.get('dust','dust')+'.npz'); XX,YY=np.meshgrid(q['x'],q['y']); H_=q['h'].astype(np.float32)/60000; Z=np.where(H_>0,H_+.0022,-.03); ny,nx=XX.shape; i=np.arange(nx*ny).reshape(ny,nx); up=Z>0; m=up[:-1,:-1]|up[:-1,1:]|up[1:,1:]|up[1:,:-1]; a,b=np.nonzero(m); F=np.stack([i[a,b],i[a,b+1],i[a+1,b+1],i[a+1,b]],-1); print('powder',XX.shape,len(F),flush=True); return np.stack([XX,YY,Z],-1).reshape(-1,3),F
def white():
    k=NT('powder'); o_=k('ShaderNodeOutputMaterial'); P=k('ShaderNodeNewGeometry').outputs['Position']; c=k.ramp(k('ShaderNodeTexNoise',{'Vector':P,'Scale':.8,'Detail':6,'Roughness':.6}).outputs[0],[(.3,(.80,.795,.79)),(.7,(.90,.893,.88))]); gr=k('ShaderNodeSeparateXYZ',{0:k('ShaderNodeTexVoronoi',{'Vector':P,'Scale':95.}).outputs['Color']}).outputs[0]; c=k.mix(k.m2('MULTIPLY',gr,.22),c,(.66,.68,.72)); b=k('ShaderNodeBsdfPrincipled',{'Base Color':c,'Roughness':.95,'Specular IOR Level':.25,'Subsurface Weight':.30,'Subsurface Radius':(.9,.8,.7),'Subsurface Scale':.05})
    vo=k('ShaderNodeTexVoronoi',{'Vector':P,'Scale':70.}); nn=k('ShaderNodeVectorMath',{0:k('ShaderNodeVectorMath',{0:vo.outputs['Color'],1:(.5,.5,.5)},operation='SUBTRACT').outputs[0]},operation='NORMALIZE').outputs[0]; gz=k('ShaderNodeBsdfGlossy',{'Color':(1,1,1,1),'Roughness':.16,'Normal':nn}); mx=k('ShaderNodeMixShader',{0:.022,1:b.outputs[0],2:gz.outputs[0]}); k.t.links.new(mx.outputs[0],o_.inputs[0]); return k.m
V,F=powder(); D=mesh('powder',V,F); D.data.materials.append(white()); LIVE_=D
_b=build
def build(p): _b(p)
A0=dict(A)
exec(compile('def shot'+open(BASE+'/t4b.py').read().split('\ndef shot')[1],'t4b2','exec'))

# leaves and wood for Cycles. colours of both sides of a leaf and of the light that comes through it
from fl import *
sys.path.insert(0,ROOT+'geo/')
def _blades(L):
    """leaves as triangles: six points, folded along the rib. uv: x tone, y kind"""
    P,D,N,ln,wd,tn,kd=L[:,:3],L[:,3:6],L[:,6:9],L[:,9:10],L[:,10:11],L[:,11],L[:,12]; S=np.cross(D,N); w=ln*wd*.5; f=w*.38; q=[P,P+D*ln*.32+S*w+N*f,P+D*ln*.32-S*w+N*f,P+D*ln*.70+S*w*.72+N*f*.7,P+D*ln*.70-S*w*.72+N*f*.7,P+D*ln]; m=[P+D*ln*.32,P+D*ln*.70]
    V=np.stack(q+m,1).reshape(-1,3).astype(np.float32); o=np.arange(len(L))[:,None]*8; F=np.concatenate([o+np.array(t) for t in ((0,6,1),(0,2,6),(1,6,7),(1,7,3),(6,2,4),(6,4,7),(3,7,5),(7,4,5))],1).reshape(-1,3).astype(np.int32); return V,F,np.repeat(np.stack([tn,kd],1),8,0).astype(np.float32)

try: import plants as PL
except Exception: PL=None
# kind: face dark, face light, back dark, back light, through dark, through light, gloss
LEAF={0:((.070,.098,.046),(.150,.180,.092),(.235,.262,.198),(.330,.352,.275),(.105,.136,.052),(.172,.208,.090),.42),1:((.300,.020,.125),(.480,.085,.285),(.300,.020,.125),(.480,.085,.285),(.250,.016,.100),(.370,.052,.205),.80),2:((.040,.092,.020),(.105,.185,.040),(.070,.130,.040),(.130,.200,.065),(.150,.290,.020),(.260,.420,.045),.40),3:((.030,.078,.017),(.090,.165,.036),(.060,.110,.035),(.115,.175,.055),(.120,.250,.018),(.220,.380,.040),.38),4:((.105,.150,.036),(.290,.300,.105),(.105,.150,.036),(.290,.300,.105),(.150,.230,.030),(.360,.380,.090),.55),5:((.024,.070,.014),(.070,.140,.028),(.060,.115,.032),(.100,.165,.050),(.120,.260,.015),(.210,.360,.030),.28),6:((.52,.44,.33),(.72,.64,.50),(.52,.44,.33),(.72,.64,.50),(.55,.47,.35),(.74,.66,.52),.9),7:((.026,.080,.020),(.070,.150,.036),(.060,.120,.040),(.095,.160,.055),(.110,.260,.018),(.190,.360,.035),.30),8:((.020,.044,.020),(.062,.100,.044),(.028,.054,.028),(.070,.104,.052),(.016,.040,.008),(.050,.096,.020),.50)}
WOOD=dict(olive=(.150,.128,.100),vine=(.110,.080,.055),stalk=(.10,.17,.05))
_lm={}
def leafmat(k):
    if k in _lm:
        try: _lm[k].name; return _lm[k]
        except Exception: pass
    f0,f1,b0,b1,t0,t1,gl=LEAF[k]; m=M('leaf%d'%k); u=m.n('ShaderNodeUVMap',uv_map='UV'); x=m.n('ShaderNodeSeparateXYZ'); m.l(u.outputs[0],x.inputs[0]); g=m.n('ShaderNodeNewGeometry'); mx=lambda a,b: m.mix(x.outputs[0],(*a,1),(*b,1)); col=m.mix(g.outputs['Backfacing'],mx(f0,f1),mx(b0,b1)); p=m.n('ShaderNodeBsdfPrincipled'); m.l(col,p.inputs['Base Color']); p.inputs['Roughness'].default_value=gl; p.inputs['Specular IOR Level'].default_value=.45 if gl<.6 else .1; t=m.n('ShaderNodeBsdfTranslucent'); m.l(mx(t0,t1),t.inputs[0]); a=m.n('ShaderNodeAddShader'); m.l(p.outputs[0],a.inputs[0]); m.l(t.outputs[0],a.inputs[1]); m.l(a.outputs[0],m.o.inputs['Surface']); _lm[k]=m.m; return m.m
def woodmat(k='olive'):
    m=M('wood_'+k); c=WOOD[k]; s=m.n('ShaderNodeBsdfPrincipled'); s.inputs['Roughness'].default_value=.85; s.inputs['Specular IOR Level'].default_value=.2; g=m.n('ShaderNodeNewGeometry'); mp=m.n('ShaderNodeMapping'); m.l(g.outputs['Position'],mp.inputs[0]); mp.inputs['Scale'].default_value=(34,34,5); z=m.n('ShaderNodeTexNoise'); m.l(mp.outputs[0],z.inputs['Vector']); z.inputs['Scale'].default_value=1.; z.inputs['Detail'].default_value=5.; r=m.n('ShaderNodeValToRGB'); m.l(z.outputs[0],r.inputs[0]); r.color_ramp.elements[0].position=.35; r.color_ramp.elements[0].color=(*[q*.45 for q in c],1); r.color_ramp.elements[1].position=.68; r.color_ramp.elements[1].color=(*[min(1,q*1.45) for q in c],1); m.l(r.outputs[0],s.inputs['Base Color']); b=m.n('ShaderNodeBump'); b.inputs['Distance'].default_value=.018; m.l(z.outputs[0],b.inputs['Height']); m.l(b.outputs[0],s.inputs['Normal']); m.l(s.outputs[0],m.o.inputs['Surface']); return m.m
def plant(name,q,wd='olive',cam=True,loc=(0,0,0)):
    """leaves of one kind make one object"""
    L,V,F=q.out() if hasattr(q,'out') else q; o=[]
    for k in np.unique(L[:,12]).astype(int):
        v,f,u=_blades(L[L[:,12]==k]); a=obj('%s_l%d'%(name,k),mesh(name,v,f,u,False),leafmat(k)); a.location=loc; a.visible_camera=cam; a.visible_glossy=cam; o.append(a)
    if len(V): w=obj(name+'_w',mesh(name+'w',V,F,None,True),woodmat(wd)); w.location=loc; w.visible_camera=cam; w.visible_glossy=cam; o.append(w)
    return o
if __name__=='__main__':
    W=int(sys.argv[sys.argv.index('--')+1]) if '--' in sys.argv else 720; sc=setup(W,round(W*.62),40,.05); c=flat('c',(.62,.605,.575),.6,.2)
    obj('floor',mesh('f',[(-20,-20,0),(20,-20,0),(20,20,0),(-20,20,0)],[(0,1,2,3)]),c); obj('wall',mesh('w',[(-20,3.2,0),(20,3.2,0),(20,3.2,7.2),(-20,3.2,7.2)],[(0,1,2,3)]),c); obj('wt',mesh('t',[(-20,3.2,7.2),(20,3.2,7.2),(20,3.8,7.2),(-20,3.8,7.2)],[(0,1,2,3)]),c)
    plant('olive',PL.move(PL.olive(),(-3.2,0,0))); plant('boug',PL.bougain(lambda u: np.array([1.5+u*5.5,3.2,7.2]),(0,-1,0)),'vine'); plant('trail',PL.trail([((x,3.2,7.2),1.) for x in np.linspace(-9.,.8,60)],lambda p:(0,-1,0)),'vine'); plant('reeds',PL.reeds([(1.4+i*.55,1.2+.2*math.sin(i*2.),0,1.) for i in range(9)],plume=.8),'stalk'); plant('big',PL.move(PL.bigleaf(),(.2,.4,0)),'stalk')
    sun(42,200,13.,(1.,.90,.76)); sky(42,200,.30,sat=.9); cam((0,-13,2.6),(0,0,3.),52.); render('/home/claude/og/film/out/green.exr',False)

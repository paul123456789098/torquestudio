# THE JOINT BETWEEN TWO SHOTS, 2: the side of a bed passes close to the lens. An oak board, a mattress, a duvet that slid over the edge
import sys,os; sys.path.insert(0,os.path.expanduser('~/claude-blend/assets/re_sonde/film') if os.path.isdir(os.path.expanduser('~/claude-blend')) else '/home/claude/work/film')
from fx import *
import bedset,numpy as np
g_=globals(); W_=g_.get('W',1440); H_=g_.get('H',312); S_=g_.get('S',48); TAG=g_.get('TAG','rl')
import fx as _fx; _fx.G_BORDER=g_.get('BORDER')
VW_=2562.; L_=3300.
def quilt():
    b=open(HERE+'/sim/drape.bin','rb').read(); nx,ny=np.frombuffer(b,np.int32,2); P=np.frombuffer(b,np.float32,offset=8).reshape(ny,nx,3).astype(np.float64)*1000
    for _ in range(3): Q=P.copy(); Q[1:-1,1:-1]=P[1:-1,1:-1]*.5+(P[:-2,1:-1]+P[2:,1:-1]+P[1:-1,:-2]+P[1:-1,2:])*.125; P=Q
    n=np.cross(np.gradient(P,axis=1),np.gradient(P,axis=0)); n/=np.linalg.norm(n,axis=-1,keepdims=True)+1e-9; n*=np.where((n[...,2:3]*.7-n[...,1:2]*.7)<0,-1,1)
    # filled with down: thick in the middle of its fields, thin along the hem
    j,i=np.mgrid[0:ny,0:nx]; dh=(ny-1-j)*7.0; r=np.random.default_rng(4); w=np.sin(i/nx*3.5*6.283*1.7+.4)*.5+np.sin(i/nx*31+j/ny*4)*.5; t=np.sqrt(np.clip(1-(1-np.clip(dh/46,0,1))**2,0,1)); T=(3.2+27*t*(.86+.10*w))[...,None]
    A=P+n*T*.72; B=P-n*T*.06; V=np.concatenate([A.reshape(-1,3),B.reshape(-1,3)])*U; me=D.meshes.new('quilt'); a=(np.arange(ny-1)[:,None]*nx+np.arange(nx-1)[None]).reshape(-1); f=np.stack([a,a+1,a+nx+1,a+nx],1); N_=nx*ny; e=(ny-1)*nx+np.arange(nx-1); hem=np.stack([e,e+1,e+1+N_,e+N_],1); F=np.concatenate([f,f[:,::-1]+N_,hem]); me.vertices.add(len(V)); me.vertices.foreach_set('co',V.astype(np.float32).reshape(-1)); me.loops.add(len(F)*4); me.loops.foreach_set('vertex_index',F.reshape(-1).astype(np.int32)); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(0,len(F)*4,4,dtype=np.int32)); me.update(calc_edges=True); me.polygons.foreach_set('use_smooth',np.ones(len(F),bool)); me.materials.append(MATS['duvet']); o=link(D.objects.new('quilt',me)); m=o.modifiers.new('s','SUBSURF'); m.levels=m.render_levels=1
    # piping along the hem, and the line of stitches above it
    h=(A[-1]+B[-1])/2; G=Group('hem'); G.add(tube([tuple(q) for q in h[::2]],3.1,12),'duvet'); k=A[-3]; s=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(k,axis=0),axis=1))]); nn=n[-3]
    for q in np.arange(8,s[-1]-8,6.2):
        p=[np.array([np.interp(q+d,s,k[:,c]) for c in range(3)])+np.array([np.interp(q+d,s,nn[:,c]) for c in range(3)])*u for d,u in((0,-.5),(2.1,.75),(4.2,-.5))]; G.add(tube([tuple(v) for v in p],.55,6),'thread')
    G.build(angle=80)
def build():
    bedset.mats()
    m,g,o=new('duvet'); v=g('ShaderNodeTexCoord',out=3); w=tex(g,'weave',v,120); sp=g('ShaderNodeSeparateColor',{0:w}); cr=tex(g,'crumple',v,900,.3); s=tex(g,'smudge',v,700); n=g('ShaderNodeTexNoise',{'Vector':g('ShaderNodeMapping',{'Vector':v,'Scale':(1.,1.,.4)}),'Scale':1.3,'Detail':4.,'Roughness':.55})
    col=g.mix(g.ramp(s,.2,.8),(.70,.675,.625),(.80,.78,.735)); col=g.mix(g.m('MULTIPLY',g.m('SUBTRACT',1.,(sp,0)),.35),col,(.46,.42,.36)); h=g.m('ADD',g.m('MULTIPLY',(cr,0),5.2),g.m('ADD',g.m('MULTIPLY',(n,0),1.6),g.m('MULTIPLY',(sp,0),.05))); b=g('ShaderNodeBump',{'Height':h,'Strength':.75,'Distance':.05}); p=g('ShaderNodeBsdfPrincipled',{'Base Color':col,'Roughness':.84,'Sheen Weight':.16,'Sheen Roughness':.4,'Specular IOR Level':.22,'Normal':b,'Subsurface Weight':.14,'Subsurface Radius':(.07,.06,.045),'Subsurface Scale':.25}); g.put(o,'Surface',p)
    surf('thread',(.62,.60,.56),.7,tile=60); surf('black',(.006,.006,.007),.9); G=Group('rail')
    G.add(plate([rr(L_,126,7,0,63,6)],34,5,5,'XZ',(0,0,0)),'oak'); G.build(angle=40)
    G=Group('mat'); G.add(box(L_,420,150,34,8,(0,222,184)),'sheet'); G.add(tube([(x,9,212) for x in np.linspace(-L_/2,L_/2,40)],3.4,12),'sheet'); G.add(tube([(x,9,156) for x in np.linspace(-L_/2,L_/2,40)],3.4,12),'sheet'); G.build(angle=60); quilt()
if g_.get('RUN',1):
    reset(); build(); s=bpy.context.scene; s.render.film_transparent=True
    a=area((-1700,-330,900),(-250,-20,120),(700,900),2300.,(1,1,1)); a2=area((1500,-260,1100),(500,-20,120),(900,500),760.,(1,1,1)); b=area((500,-430,-900),(100,-40,60),(2600,420),1250.,(1,1,1)); c=area((0,-2600,900),(0,0,80),(2600,900),420.,(1,1,1)); e=area((-300,-2400,-700),(0,0,60),(2600,700),260.,(1,1,1)); group('top',[a,a2,c]); group('low',[b,e])
    zc=g_.get('ZC',92.); o=lens((0,-9000,zc),(0,0,zc),36*9000/VW_,.95,focus=(0,-30,zc))
    out=g_.get('OUT') or (os.path.expanduser('~/claude-blend/out/re_sonde/film/') if MAC else '/home/claude/work/film/out/')
    if g_.get('PLATE'): expose(out+TAG,W_,H_,S_,depth=False,**g_.get('SH',{}))
    else: shoot(out+TAG+'.exr',W_,H_,S_,**g_.get('SH',{}))

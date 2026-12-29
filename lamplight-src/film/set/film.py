# the film: set, light, cameras, moves
import sys,os,json,math,time,random; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import set as S,dress,shoot; from set import *
LC=Vector((-18.9,-12.6,.62)); LAMP=Vector((-18.9,-12.6,2.05)); GR=['sky','lamps','shop','sign','drums','beam']
D2R=math.radians
# ---- camera places. az: direction from the camera to the machine, aim: how far the lens looks away from it
SH=dict(
 H=dict(az=30.6,r=5.11,h=1.20,aim=24.2,pit=0,mm=23,sx=0,sy=.155,f=5.0,N=2.0),
 V=dict(az=-12,r=4.80,h=1.40,aim=-15,pit=0,mm=25,sx=0,sy=.13,f=4.7,N=2.2),
 C=dict(az=-60,r=4.83,h=1.40,aim=0,pit=0,mm=25,sx=.12,sy=.13,f=4.7,N=2.2),
 G=dict(az=-135,r=4.70,h=.42,aim=-16.3,pit=0,mm=19.5,sx=0,sy=.146,f=4.0,N=2.8),
 R=dict(az=-195,r=5.75,h=3.3,aim=15,pit=0,mm=21,sx=0,sy=-.045,f=5.8,N=2.8),
 F=dict(p=(-18.06,-7.81,4.9),yaw=213.5,pit=0,mm=20,sx=-.0966,sy=-.050,f=9.0,N=2.8),
 X=dict(p=(-9.5,-24,15),yaw=122,pit=-28,mm=22,sx=0,sy=0,f=18,N=4),
)
import table as _T; SH['T']=dict(_T.CAM)
def cam(k):
    """a place turned into plain numbers: position, yaw, pitch, lens, shift, focus, stop"""
    c=dict(SH[k]) if isinstance(k,str) else dict(k)
    if 'az' in c:
        a=D2R(c['az']); c['p']=(LC.x-c['r']*math.cos(a),LC.y-c['r']*math.sin(a),c['h']); c['yaw']=c['az']+c['aim']
    return c
def setcam(c):
    a,b=D2R(c['yaw']),D2R(c['pit']); p=Vector(c['p']); o=camera(p,p+Vector((math.cos(a)*math.cos(b),math.sin(a)*math.cos(b),math.sin(b))),c['mm'],c['f'],c['N'],(c['sx'],c['sy']),c.get('roll',0)); return o
def face(az,off=-18.6): return az+180+off+90          # turn of the machine that shows it to a camera at az
TURN={k:face(SH[k].get('az',227.8)) for k in 'HVCGR'}; TURN['G']=face(-135,4); TURN['M']=0; TURN['T']=face(117); TURN['F']=face(117); TURN['X']=face(80)
def local(k,v,s=1.6):
    """a point given in the machine's own frame, as it stands at place k"""
    a=D2R(TURN[k]); x,y,z=(c*s for c in v); return (LC.x+x*math.cos(a)-y*math.sin(a),LC.y+x*math.sin(a)+y*math.cos(a),LC.z+z)
def look(p,t): d=Vector(t)-Vector(p); return dict(p=tuple(p),yaw=math.degrees(math.atan2(d.y,d.x)),pit=math.degrees(math.atan2(d.z,math.hypot(d.x,d.y))))
_a,_b=local('M',(.95,-.80,.80)),local('M',(.27,-.02,.63)); SH['M']=dict(look(_a,_b),mm=42,sx=.13,sy=0,f=(Vector(_a)-Vector(_b)).length,N=2.8)
# ---- what the lantern throws: yaw and pitch of the picture, half width (tangent), strength
AIM=dict(H=(100,17,.55,0),V=(-50,20,.50,8),C=(-110.8,12.7,.62,4),G=(170.8,17,.55,7),R=(-132.2,15.6,.56,4.6),M=(-132.2,15.6,.56,0),T=(-132.2,15.6,.56,0),F=(-132.2,15.6,.56,0),X=(59,22,.40,11))
FOUR=[(87,29,.36,1),(135,11,.18,0),(0,36,.42,3),(-60,-20,.60,2)]   # the last place: four pictures at once (yaw, pitch, half width, game)
CELL=dict(H=0,V=0,C=1,G=2,R=3,M=0,T=0,F=0,X=0)
# ---- light of every place, on top of the base strength
MIX=dict(
 H=dict(sky=1,lamps=1,shop=1,sign=1,drums=1),V=dict(sky=.62,lamps=.60,shop=.90,sign=.5,drums=1),C=dict(sky=.60,lamps=.55,shop=.90,sign=.45,drums=1),G=dict(sky=.58,lamps=.62,shop=1,sign=.45,drums=1.1),R=dict(sky=.58,lamps=.60,shop=1,sign=.45,drums=1),
 M=dict(sky=.66,lamps=.9,shop=1.1,sign=.9,drums=1.1,kg=1,kl=1),T=dict(sky=.28,lamps=.78,shop=1.05,sign=.8,drums=1.1,**{'w%d'%i:.25 for i in range(8)}),F=dict(sky=.30,lamps=.80,shop=1.5,sign=.35,drums=1,**{'w%d'%i:1 for i in range(8)}),X=dict(sky=.34,lamps=.80,shop=.72,sign=1.4,drums=2.2,**{'w%d'%i:.7 for i in range(8)}))
BASE=dict(sky=1.0,lamps=1.0,shop=1.0,sign=1.0,drums=1.0,beam=1.0)
class Film: mode=''
def atlas_skin(i):
    """drum skin: one third of the four pictures"""
    s=N('atlas%d'%i); u=s.n('UVMap',uv_map='UVMap'); mp=s.n('Mapping'); mp.inputs['Scale'].default_value=(1/3,1,1); mp.inputs['Location'].default_value=(i/3,.125,0); s.l(u.outputs[0],mp.inputs[0]); t=s.n('TexImage',extension='REPEAT',interpolation='Cubic'); t.image=bpy.data.images.load(os.path.join(HERE,'atlas.jpg'),check_existing=True); s.l(mp.outputs[0],t.inputs[0]); lp=s.n('LightPath'); see=s.math('LESS_THAN',s.math('ADD',lp.outputs['Diffuse Depth'],lp.outputs['Glossy Depth']),.5); sp=s.n('Value'); sp.name='split'; sp.outputs[0].default_value=0; k=s.math('SUBTRACT',1.0,s.math('MULTIPLY',see,sp.outputs[0])); s.bs(col=(.03,.03,.03),rough=.12,emit=t.outputs[0],es=1.0); e=s.b.inputs['Emission Strength']; m=s.n('Math',operation='MULTIPLY'); s.l(k,m.inputs[0]); m.inputs[1].default_value=1.0; m.name='es'; s.l(m.outputs[0],e); s.m['g']='drums'; return s.m
def seen_skin():
    s=N('seen'); lp=s.n('LightPath'); see=s.math('LESS_THAN',s.math('ADD',lp.outputs['Diffuse Depth'],lp.outputs['Glossy Depth']),.5); em=s.n('Emission'); em.inputs[0].default_value=(1,1,1,1); s.l(see,em.inputs[1]); tr=s.n('BsdfTransparent'); ad=s.n('AddShader'); s.l(em.outputs[0],ad.inputs[0]); s.l(tr.outputs[0],ad.inputs[1])
    ou=[q for q in s.m.node_tree.nodes if q.type=='OUTPUT_MATERIAL'] or [s.n('OutputMaterial')]; s.l(ad.outputs[0],ou[0].inputs[0]); return s.m
def split(F,on):
    for i in range(3): F.P['skin%d'%i].data.materials[0].node_tree.nodes['split'].outputs[0].default_value=1 if on else 0; F.seen[i].hide_render=not on
def projector(objs):
    """a point of light behind the drums: throws what stands on the pay line, three strips, each with its own turn"""
    l=bpy.data.lights.new('BEAM','POINT'); l.energy=900; l.shadow_soft_size=.012; o=bpy.data.objects.new('BEAM',l); o.location=LAMP; o.lightgroup='beam'; bpy.context.scene.collection.objects.link(o); l.use_nodes=True; nt=l.node_tree; N_=nt.nodes; L=nt.links; N_.clear()
    def n(t,**k):
        q=N_.new('ShaderNode'+t)
        for a,v in k.items(): setattr(q,a,v)
        return q
    def m(op,a,b=None,c=None,cl=False):
        q=n('Math',operation=op,use_clamp=cl)
        for i,v in enumerate((a,b,c)):
            if v is None: continue
            if hasattr(v,'is_output'): L.new(v,q.inputs[i])
            else: q.inputs[i].default_value=v
        return q.outputs[0]
    def val(nm,v): q=n('Value'); q.name=nm; q.outputs[0].default_value=v; return q.outputs[0]
    ge=n('NewGeometry')
    def dotv(nm):
        c=n('CombineXYZ'); c.name=nm; q=n('VectorMath',operation='DOT_PRODUCT'); L.new(ge.outputs['Incoming'],q.inputs[0]); L.new(c.outputs[0],q.inputs[1]); return q.outputs['Value']
    dx,dy,z=dotv('ax'),dotv('ay'),dotv('az'); zz=m('MAXIMUM',z,1e-4); hw=val('hw',.6); px=m('DIVIDE',m('DIVIDE',dx,zz),hw); py=m('MULTIPLY',m('DIVIDE',m('DIVIDE',dy,zz),hw),1.5)
    U=m('MULTIPLY_ADD',px,.5,.5); col=m('FLOOR',m('MULTIPLY',U,3.0)); t0,t1,t2=val('t0',0),val('t1',0),val('t2',0); is1=m('COMPARE',col,1.0,.1); is2=m('COMPARE',col,2.0,.1); is0=m('COMPARE',col,0.0,.1); off=m('ADD',m('ADD',m('MULTIPLY',is0,t0),m('MULTIPLY',is1,t1)),m('MULTIPLY',is2,t2)); V=m('ADD',m('ADD',off,.125),m('MULTIPLY',py,.125))
    cb=n('CombineXYZ'); L.new(U,cb.inputs[0]); L.new(V,cb.inputs[1]); im=n('TexImage',extension='REPEAT'); im.image=bpy.data.images.load(os.path.join(HERE,'atlas.jpg'),check_existing=True); L.new(cb.outputs[0],im.inputs[0])
    def edge(v,w): return m('MULTIPLY',m('SUBTRACT',1.0,m('ABSOLUTE',v)),1/w,cl=True)
    e=m('MULTIPLY',edge(px,.012),edge(py,.018)); e=m('MULTIPLY',e,m('GREATER_THAN',z,0)); fr=m('FRACT',m('MULTIPLY',U,3.0)); gap=m('MULTIPLY',m('SUBTRACT',.5,m('ABSOLUTE',m('SUBTRACT',fr,.5))),1/.02,cl=True); e=m('MULTIPLY',e,gap)
    mx=n('Mix',data_type='RGBA'); L.new(e,mx.inputs[0]); mx.inputs[6].default_value=(.02,.0124,.006,1); L.new(im.outputs[0],mx.inputs[7]); wh=val('white',0.0); m2=n('Mix',data_type='RGBA'); L.new(wh,m2.inputs[0]); L.new(mx.outputs[2],m2.inputs[6]); m2.inputs[7].default_value=(1,1,1,1); em=n('Emission'); L.new(m2.outputs[2],em.inputs[0]); lp=n('LightPath'); L.new(m('GREATER_THAN',lp.outputs['Ray Depth'],1.5),em.inputs[1]); ou=n('OutputLight'); L.new(em.outputs[0],ou.inputs[0])
    # its twin is plain white and only reaches what the lens sees directly: the picture is laid into it afterwards, sharp
    l2=bpy.data.lights.new('WHITE','POINT'); l2.energy=900; l2.shadow_soft_size=.012; o2=bpy.data.objects.new('WHITE',l2); o2.location=LAMP; o2.lightgroup='white'; bpy.context.scene.collection.objects.link(o2); l2.use_nodes=True; nt=l2.node_tree; N_=nt.nodes; L=nt.links; N_.clear(); em=n('Emission'); em.inputs[0].default_value=(1,1,1,1); lp=n('LightPath'); L.new(m('LESS_THAN',lp.outputs['Ray Depth'],1.5),em.inputs[1]); ou=n('OutputLight'); L.new(em.outputs[0],ou.inputs[0])
    for nm,at in(('blk','blocker_collection'),('rcv','receiver_collection')):
        c=bpy.data.collections.new('beam_'+nm)
        for q in objs: c.objects.link(q)
        for t in(o,o2): setattr(t.light_linking,at,c)
        for x in c.collection_objects: x.light_linking.link_state='EXCLUDE'
    return o
def aim(F,yaw,pit,hw,w,th=(0,0,0),white=0,bounce=True):
    """distance is paid back a little, so that a far wall is not dark: strength follows w only"""
    o=F.beam; a,b=D2R(yaw),D2R(pit); d=Vector((math.cos(a)*math.cos(b),math.sin(a)*math.cos(b),math.sin(b))); r=Vector((math.sin(a),-math.cos(a),0)); u=r.cross(d); n=o.data.node_tree.nodes
    for nm,v in(('ax',r),('ay',u),('az',d)):
        for i in range(3): n[nm].inputs[i].default_value=v[i]
    n['hw'].outputs[0].default_value=hw; n['white'].outputs[0].default_value=white
    for i in range(3): n['t%d'%i].outputs[0].default_value=th[i]
    o.data.energy=900*w*BASE['beam']; o.hide_render=w<=0 or not bounce; q=bpy.data.objects['WHITE']; q.data.energy=900*w*BASE['beam']; q.hide_render=w<=0
def reels(F,th):
    """th: turns of the three drums in picture units (1 = once round)"""
    for i in range(3):
        for q in('drum%d'%i,'skin%d'%i): F.P[q].rotation_euler=(2*math.pi*th[i],0,0)
def lights(F,**w):
    """strength of every group; the windows of the questions stay dark unless a place lights them"""
    for g,L in F.lights.items():
        k=w.get(g,0 if g[0] in 'wk' else 1)*BASE.get(g,1); tint=F.tint.get(g,(1,1,1))
        for kind,ob,v in L:
            if kind=='lamp': ob.energy=v*k
            elif kind=='mat': ob.default_value=v*k
            elif kind=='world': ob.default_value=v*k
def keys(F):
    """two small lamps for the close look: one on the gears, one on the lever"""
    a=D2R(TURN['M']); W=lambda x,y,z: Vector((LC.x+1.6*(x*math.cos(a)-y*math.sin(a)),LC.y+1.6*(x*math.sin(a)+y*math.cos(a)),LC.z+1.6*z)); F.keys=[]
    for g,p,t,e,sz in(('kg',(.95,-1.10,.55),(.38,-.02,.63),200,17),('kl',(.20,-1.35,.45),(.545,0,1.0),420,15),('kl',(1.5,-.9,.9),(.545,0,.66),130,8)):
        l=bpy.data.lights.new(g,'SPOT'); l.energy=e; l.color=(1,.74,.46); l.spot_size=math.radians(sz); l.spot_blend=.75; l.shadow_soft_size=.03; o=bpy.data.objects.new(g,l); o.location=W(*p); o.rotation_euler=(W(*t)-W(*p)).to_track_quat('-Z','Y').to_euler(); o.lightgroup=g; bpy.context.scene.collection.objects.link(o); F.keys.append(o)
def open_set(tex=None,kill_more=(),rain=9000,inside=False,sign=True,coins=False,table=False,faq=False):
    F=Film(); t=time.time(); S.start(); kill('Vespa','paris_streetlight_01c','paris_streetlight_01d','Street_Barriers','Paris_Bollard','Liquorbottle','paris_bistrofront','Banner','Menusign_Large','Conifer','forest_ground','geomcache_01c6','geomcache_01c5','stringlights_hook5/',*([] if inside else ['Props_Interior']),*kill_more)
    for o in list(bpy.data.objects):          # baskets of the lamps that are gone, the long lamp cable across the first screen
        if 'Streetlight_Flowers' in (o.get('path') or ''):
            c=centre(o)
            if min((c-Vector((-20.7,-14.1,3))).length,(c-Vector((-15.3,-7.8,3))).length)<1.6: bpy.data.objects.remove(o)
    wet(); S.windows(.42,1.7,0); S.lamps(1); S.sky(rot=125,s=1.0,tint=(.43,.65,1.50)); F.P,F.E=machine(LC,TURN['H'],rain=rain); beads=bpy.data.objects['beads']; bpy.context.view_layer.update(); mw=beads.matrix_world.copy(); beads.parent=F.E; beads.matrix_parent_inverse=F.E.matrix_world.inverted(); beads.matrix_world=mw
    for i in range(3): F.P['skin%d'%i].data.materials.clear(); F.P['skin%d'%i].data.materials.append(atlas_skin(i)); F.P['skin%d'%i].rotation_mode='XYZ'
    F.seen=[]; sm=seen_skin()
    for i in range(3): q=F.P['skin%d'%i].copy(); q.data=q.data.copy(); q.data.materials.clear(); q.data.materials.append(sm); q.name='seen%d'%i; bpy.context.scene.collection.objects.link(q); q.scale=(1,1.0012,1.0012); q.lightgroup='skin'; q.hide_render=True; F.seen.append(q)
    keys(F)
    F.foot=dress.foot((LC.x,LC.y,.16)); F.sign=dress.sign([-18.05,-5.4],[-.577,-.817],3.9,L=6.6) if sign else []
    for o in bpy.data.objects:
        if o.type=='MESH' and not o.lightgroup: o.lightgroup='shop'
    F.beam=projector([o for k,o in F.P.items()]+[beads]+list(F.sign if isinstance(F.sign,(list,tuple)) else [F.sign])+F.seen); F.tint={}
    # strengths by group, so that a place can have its own light
    G={g:[] for g in GR+['skin','kg','kl']}; mg={}
    for o in bpy.data.objects:
        if o.type=='LIGHT' and o.name not in('BEAM','WHITE'): G[o.lightgroup].append(('lamp',o.data,o.data.energy*{'lamps':2.7,'shop':1.3}.get(o.lightgroup,1)))
        elif o.type=='MESH':
            for sl in o.material_slots:
                if sl.material and sl.material.name not in mg: mg[sl.material.name]=o.lightgroup
    for nm,g in mg.items():
        M=bpy.data.materials[nm]
        if not M.node_tree: continue
        for q in M.node_tree.nodes:
            if q.type=='BSDF_PRINCIPLED':
                e=q.inputs['Emission Strength']; c=q.inputs['Emission Color']
                if e.is_linked:
                    if 'es' in M.node_tree.nodes: G[g].append(('mat',M.node_tree.nodes['es'].inputs[1],1.0))
                elif e.default_value>0 and (c.is_linked or max(c.default_value[:3])>0): G[g].append(('mat',e,e.default_value*{'lamps':2.7,'shop':1.3,'drums':1.0}.get(g,1)))
            elif q.type=='EMISSION' and not q.inputs[1].is_linked: G[g].append(('mat',q.inputs[1],q.inputs[1].default_value*{'lamps':2.7,'shop':1.3}.get(g,1)))
    G['sky'].append(('world',bpy.context.scene.world.node_tree.nodes['Background'].inputs[1],1.0)); F.lights=G; lights(F)
    if coins: import coins as C; F.coins=C.build(F)
    if table: import table as T; F.table=T.build(F)
    if faq:
        import faq as Q; F.faq=Q.build(F)
    manhole(F); print('set %.0fs'%(time.time()-t),{k:len(v) for k,v in G.items()},flush=True); return F
def manhole(F,c=(-18.5756,-11.2053),dz=-.034,R=.86):
    """the iron cover and its ring of stones stood above the pavement with open gaps around: set them level and close the joints"""
    for o in bpy.data.objects:
        if o.type!='MESH' or 'Road_01' not in (o.get('path') or ''): continue
        me=o.data; v=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',v); M=np.array(o.matrix_world); w=v.reshape(-1,3)@M[:3,:3].T+M[:3,3]; near=np.hypot(w[:,0]-c[0],w[:,1]-c[1])<1.6
        if not near.any(): continue
        f=np.empty(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',f); f=f.reshape(-1,3); _,inv=np.unique(np.round(w*2000).astype(np.int64),axis=0,return_inverse=True); inv=inv.ravel(); p=np.arange(inv.max()+1)
        def root(a):
            while p[a]!=a: p[a]=p[p[a]]; a=p[a]
            return a
        for t in inv[f[near[f].any(1)]]:
            q=root(t[0])
            for y in t[1:]: p[root(y)]=q
        I={}
        for i in np.nonzero(near)[0]: I.setdefault(root(inv[i]),[]).append(i)
        L=[i for q in I.values() if np.hypot(w[q,0]-c[0],w[q,1]-c[1]).max()<R for i in q]
        if not L: continue
        w[L,2]+=dz; W=np.linalg.inv(M); me.vertices.foreach_set('co',(w@W[:3,:3].T+W[:3,3]).astype(np.float32).ravel()); me.update()
    n=64; me=bpy.data.meshes.new('mortar'); me.from_pydata([(c[0]+.97*math.cos(2*math.pi*i/n),c[1]+.97*math.sin(2*math.pi*i/n),.172) for i in range(n)],[],[tuple(range(n))]); me.materials.append(dress.pmat('mortar',(.030,.027,.025),.42)); o=bpy.data.objects.new('mortar',me); o.lightgroup='shop'; bpy.context.scene.collection.objects.link(o)
    if getattr(F,'coins',None):
        P=F.cp; k=(np.hypot(P[...,0]-c[0],P[...,1]-c[1])<.80)&(P[...,2]<.32); P[...,2]+=dz*k; F.cx=[(x,y,z+(dz if math.hypot(x-c[0],y-c[1])<.80 else 0),*r) for x,y,z,*r in F.cx]
def merge(F,on=True):
    """for the moves everything but the throw of the lantern is one light"""
    for o in list(bpy.data.objects)+[bpy.context.scene.world]:
        if o.name in('BEAM','WHITE') or not hasattr(o,'lightgroup'): continue
        if on: o['lg']=o.get('lg') or o.lightgroup; o.lightgroup='rest'
        elif o.get('lg'): o.lightgroup=o['lg']
def stand(F,k,beam=True):
    """everything as it is when the camera rests at place k"""
    F.E.rotation_euler=(0,0,D2R(TURN[k])); th=[CELL[k]/4]*3; reels(F,th); y,p,h,w=AIM[k]; aim(F,y,p,h,w if beam else 0,th,bounce=k!='X'); lights(F,**MIX[k]); setcam(cam(k))
    if getattr(F,'faq',None): import faq as Q; Q.lower([1]*8)
    bpy.context.view_layer.update()

# what is shot: the places (every light on its own) and the frames of the moves
import bpy,os,sys,json,math,time
from mathutils import Vector,Matrix
import film as FI,moves as MV,coins as CN,shoot
from film import *
def groups_only(names):
    """only the wanted light groups stay: every extra one costs time"""
    vl=bpy.context.scene.view_layers[0]
    for g in list(vl.lightgroups):
        if g.name not in names:
            for i,q in enumerate(vl.lightgroups):
                if q.name==g.name: vl.active_lightgroup_index=i; break
            bpy.ops.scene.view_layer_remove_lightgroup()
    shoot.groups(names)
G0=['sky','lamps','shop','sign','drums']
PL=dict(H=G0+['skin'],V=G0+['skin','beam','white'],C=G0+['skin','beam','white'],G=G0+['skin','beam','white'],R=G0+['skin','beam','white'],M=G0+['skin','kg','kl'],T=G0+['candle'],F=G0+['w%d'%i for i in range(8)],X=G0+['w','white'])
def regroup(F,k):
    merge(F,False)
    for o in bpy.data.objects:
        if o.type=='MESH' and o.name.startswith('blind_') and k=='X': o.lightgroup='w'
        if o.name in('candle','flame') or o.name.startswith('candle'): o.lightgroup='candle' if k=='T' else 'shop'
def plate(F,k,out,W=2880,H=1620,spp=192,gpu=False):
    regroup(F,k); stand(F,k); CN.show(F,F.coins,130 if k in 'GRMTFX' else None); FI.split(F,k in 'HVCGRM'); F.P['arm'].hide_render=k in 'HVCGR'
    if k in 'TFM': bpy.data.objects['WHITE'].hide_render=True; bpy.data.objects['BEAM'].hide_render=True
    engine(W,H,spp,gpu=gpu); groups_only(PL[k]); d=shoot.shoot(out,PL[k],still=False); json.dump(dict(meta=MV.meta(dict(turn=TURN[k],th=[CELL[k]/4]*3,aim=AIM[k],four=k=='X')),lamp=list(LAMP),lc=list(LC),mix=MIX[k]),open(out+'.json','w')); F.P['arm'].hide_render=False; FI.split(F,False); return d
LIVE=('HV','VC','CG','GR','RM')              # here the drums are drawn by the page: the frame only says where they show
def frame(F,mv,i,out,W=2304,H=1296,spp=64,gpu=False):
    if F.mode!='m': merge(F,True); F.mode='m'
    for q in F.seen: q.lightgroup='skin'
    o=MV.at(mv[0],mv[1],i/(MV.N[mv]-1)); MV.put(F,o); FI.split(F,mv in LIVE); engine(W,H,spp,gpu=gpu); on=o['aim'][3]>0; g=['rest']+(['skin'] if mv in LIVE else [])+(['white'] if on else [])+(['beam'] if on and not o['four'] else []); groups_only(g); d=shoot.shoot(out,g,still=False); FI.split(F,False); json.dump(MV.meta(o),open(out+'.json','w')); return d
def depth(F,out,W,H):
    """plain distance, no lens: one ray through the middle of every pixel"""
    sc=bpy.context.scene; c=sc.camera.data; f=c.dof.use_dof; c.dof.use_dof=False; engine(W,H,1); sc.cycles.pixel_filter_type='BOX'; sc.cycles.filter_width=.01; b=sc.cycles.max_bounces; sc.cycles.max_bounces=0; groups_only([]); L=[o for o in bpy.data.objects if o.type=='LIGHT' and not o.hide_render]
    for o in L: o.hide_render=True
    d=shoot.zonly(out)
    for o in L: o.hide_render=False
    c.dof.use_dof=f; sc.cycles.pixel_filter_type='BLACKMAN_HARRIS'; sc.cycles.filter_width=1.5; sc.cycles.max_bounces=b; return d

def box(sc,P,W,H,pad=.012):
    from bpy_extras.object_utils import world_to_camera_view as w2c
    q=[w2c(sc,sc.camera,p) for p in P]; x0,x1,y0,y1=min(v.x for v in q)-pad,max(v.x for v in q)+pad,min(v.y for v in q)-pad*W/H,max(v.y for v in q)+pad*W/H; r=sc.render; r.use_border=True; r.use_crop_to_border=False; r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=max(0,x0),min(1,x1),max(0,y0),min(1,y1); return [max(0,x0),max(0,1-y1),min(1,x1),min(1,1-y0)]
def nobox(): bpy.context.scene.render.use_border=False
def foil(on):
    for i in(0,1): bpy.data.materials['ticket%d'%i].node_tree.nodes['foil'].outputs[0].default_value=1 if on else 0
def bare(F,out,W,H,spp,gpu):
    """the tickets without their foil, only where they lie"""
    import table as TB
    regroup(F,'T'); stand(F,'T'); CN.show(F,F.coins,130); foil(False); bpy.data.objects['WHITE'].hide_render=bpy.data.objects['BEAM'].hide_render=True; engine(W,H,spp,gpu=gpu); groups_only(PL['T']); b=box(bpy.context.scene,[Vector(p) for c in TB.corners() for p in c],W,H,.004); d=shoot.shoot(out,PL['T'],still=False); nobox(); foil(True); json.dump(dict(box=b),open(out+'.json','w')); return d
def alone(F,objs,out,W,H,spp,gpu,P,pad=.012):
    """one thing cut out of the set, lit by all of it"""
    sc=bpy.context.scene; L=[o for o in bpy.data.objects if o.type=='MESH' and o not in objs and not o.is_holdout]
    for o in L: o.is_holdout=True
    sc.render.film_transparent=True; engine(W,H,spp,gpu=gpu); sc.render.film_transparent=True; groups_only([]); b=box(sc,P,W,H,pad); d=shoot.shoot(out,['all'],still=False); nobox(); sc.render.film_transparent=False
    for o in L: o.is_holdout=False
    return d,b
NARM=9
def armtip(F,a): M=F.P['arm'].parent.matrix_world; c,s=math.cos(a),math.sin(a); return [M@Vector((.470+x+dx,-z*s+dy,.632+z*c+dz)) for x,z in((.067,.485),(.0,.03),(.036,.26)) for dx in(-.07,.07) for dy in(-.07,.07) for dz in(-.07,.07)]
def arm(F,k,j,out,W,H,spp,gpu):
    """the lever on its way down"""
    if F.mode!='m': merge(F,True); F.mode='m'
    stand(F,k); CN.show(F,F.coins,130 if k in 'GR' else None); FI.split(F,False); A=F.P['arm']; a=lambda x: math.radians(8+70*x); P=[p for x in(0,.25,.5,.75,1) for p in armtip(F,a(x))]; A.rotation_euler=(a(j/(NARM-1)),0,0); bpy.context.view_layer.update(); d,b=alone(F,[A],out,W,H,spp,gpu,P); A.rotation_euler=(a(0),0,0); json.dump(dict(box=b,j=j,n=NARM),open(out+'.json','w')); return d
def coin(F,out,W,H,spp,gpu):
    """a token held over the left ticket"""
    import table as TB
    if F.mode!='m': merge(F,True); F.mode='m'
    stand(F,'T'); CN.show(F,F.coins,130); c=F.table['coin']; m=c.matrix_world.copy(); T=TB.B@Matrix.Translation((TB.TK[0][0],TB.TK[0][1]+.062,.0245)); c.matrix_world=T@Matrix.Rotation(math.radians(-24),4,'Z')@Matrix.Rotation(math.radians(62),4,'X')@Matrix.Rotation(math.radians(12),4,'Y')@Matrix.Rotation(.3,4,'Z')@Matrix.Scale(.505,4); bpy.context.view_layer.update(); r=.043*.505*1.1; o=c.matrix_world.translation; P=[o+Vector((x,y,z))*r for x in(-1,1) for y in(-1,1) for z in(-1,1)]; bpy.data.objects['WHITE'].hide_render=bpy.data.objects['BEAM'].hide_render=True; d,b=alone(F,[c],out,W,H,spp,gpu,P,.004); c.matrix_world=m; json.dump(dict(box=b),open(out+'.json','w')); return d

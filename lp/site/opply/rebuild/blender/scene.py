# shelf bay. run(mode) builds the set and renders one pass
import sys, os
D=os.environ.get('OPDIR') or os.path.expanduser('~/claude-blend/assets/re_opply'); sys.path.insert(0,D)
from jar import *; from shelf import fixture, riser, tag; from goods import carton, bar; from mats import *; import mats, json
import numpy as np
texdir(D+'/tex')
CAM=dict(loc=(-.16,-9.25,1.72),tgt=(-.16,0,1.07),lens=52); PW,PH=3328,1820; PW2,PTOP,PBOT=3728,920,140; PH2=PH+PTOP+PBOT; SHY=(PTOP-PBOT)/2/PW2; RIS=.55
JX=(.42,1.32,2.22); JY=(-.62,.24,1.02); HERO=(1,0); HY=-1.16
def load_pouch(i,mat):
    z=np.load(D+f'/pouch{i}.npz'); v=z['v']; f=z['f']; n=z['n']; uv=z['uv']; faces=[];k=0
    for c in n: faces.append(tuple(int(q) for q in f[k:k+c])); k+=c
    o=mesh_obj(f'pouch{i}',[tuple(map(float,p)) for p in v],faces); l=o.data.uv_layers.new(name='UVMap'); l.data.foreach_set('uv',uv.astype(np.float32).ravel()); o.data.materials.append(mat); return o
def inst(objs,loc,rz=0,sc=1,parent=None):
    e=link(bpy.data.objects.new('e',None)); e.location=loc; e.rotation_euler.z=rz; e.scale=(sc,)*3
    if parent: e.parent=parent
    out=[]
    for o in objs:
        c=link(bpy.data.objects.new(o.name+'_i',o.data)); c.parent=e; c.matrix_local=o.matrix_basis.copy(); out.append(c)
        for m in o.modifiers:
            n=c.modifiers.new(m.name,m.type)
            for k in ('width','segments','limit_method','angle_limit'):
                if hasattr(m,k): setattr(n,k,getattr(m,k))
    return e,out
def hide(objs): 
    for o in objs: o.hide_render=True; o.hide_viewport=True
def jar_parts(seg=256,print_='print_jar.png'):
    mg,ms,ml,md=m_glass(),m_spread(),m_label(print_),m_lid()
    g=glass(seg); g.data.materials.append(mg); lg=lugs(); lg.data.materials.append(mg); a,b=spread(.80,False,seg//2); a.data.materials.append(ms); b.data.materials.append(ms)
    lb=label(seg,6); lb.data.materials.append(ml); l1,l2=lid(seg); l1.data.materials.append(md); l2.data.materials.append(md); l1.location.z=l2.location.z=.815
    return [g,lg,a,b,lb,l1,l2]
def set_shelf(blank=True):
    S=dict(shelf=[],goods=[],jars={},tags=[],lay=dict(goods=[],tags=[]))
    F,P=fixture(); S['shelf']+=F; steel=m_steel(); wall=m_steel(lo=.44,hi=.49,name='wallsteel')
    for o in F:
        for i,m in enumerate(o.data.materials):
            if m and m.name.startswith('steel'): o.data.materials[i]=wall if o.name.startswith('back') else steel
    S['shelf']+=riser(-.86,9,1.42,2.34,RIS,steel)
    sfx='_blank' if blank else ''
    R=random.Random(4)
    J=jar_parts(256,'print_jar.png')
    for li,x in enumerate(JX):
        for d,y in enumerate(JY):
            r=0 if (li,d)==HERO else R.uniform(-.10,.10); dx,dy=(0,0) if (li,d)==HERO else (R.uniform(-.012,.012),R.uniform(-.012,.012)); y=HY if (li,d)==HERO else y; e,c=inst(J,(x+dx,y+dy,0),r); S['jars'][(li,d)]=c; S['lay'].setdefault('jars',[]).append([li,d,x+dx,y+dy,r])
    hide(J)
    p0=load_pouch(0,m_film(f'print_pouch{sfx}.png')); p1=load_pouch(1,p0.data.materials[0])
    for k,(x,y,o,r) in enumerate(((1.44,1.86,p0,.03),(2.80,1.88,p1,-.04))):
        e,c=inst([o],(x,y,RIS),r,.84); S['goods']+=c; S['lay']['goods'].append(['pouch%d'%(0 if o is p0 else 1),x,y,RIS,r,.84])
    hide([p0,p1])
    mc=m_card(f'print_carton{sfx}.png'); side,_=mat('cardside',col('#FFB938'),.42); c1,fl=carton(1.22,1.72,.46); c1.data.materials.append(mc); c1.data.materials.append(side); fl.data.materials.append(side)
    for p in c1.data.polygons: p.material_index=0 if p.normal.y<-.7 else 1
    for (x,y,r) in ((.04,1.86,-.02),):
        e,c=inst([c1,fl],(x,y,RIS),r); S['goods']+=c; S['lay']['goods'].append(['carton',x,y,RIS,r,1])
    hide([c1,fl])
    br=bar(); br.data.materials.append(m_card(f'print_bar{sfx}.png')); n=(3,4,3)
    for k,x in enumerate((-.66,-1.49,-2.31)):
        for d in range(n[k]):
            xx,yy,r=x+R.uniform(-.012,.012),-.62+R.uniform(-.018,.018),R.uniform(-.02,.02); e,c=inst([br],(xx,yy,d*.1175),r); S['goods']+=c; S['lay']['goods'].append(['bar',xx,yy,d*.1175,r,1])
    hide([br])
    tb,ts=tag(.68,.35)
    for i in range(14):
        x=-.16+.84*(i-6.5); e,c=inst([tb],(x,-1.635,-.20)); e.rotation_euler.x=math.radians(-11); k=link(bpy.data.objects.new('scr',ts.data)); k.parent=e; k.location=(0,-.026,0); S['shelf']+=c+[k]; S['lay']['tags'].append([x,-1.635,-.20])
    hide([tb,ts]); return S
def lights(cam=False,k=1):
    L=[]; V=(.46,.10,1.0); T=(.05,.80,.86)
    L.append(area('led',(0,-1.30,3.84),(0,-.70,0),(18,.09),250,(1,.94,.97),cam))        # shelf strip: the key
    L.append(area('wash',(-7.2,-2.2,3.6),(-2.6,2.3,.3),(.8,2.4),150,V,cam))               # violet pool on the back panel
    L.append(area('back',(3.0,.9,3.80),(2.6,2.3,1.6),(5.2,.12),60,V,cam))                 # violet from above behind the packs
    L.append(area('kick',(8.2,-2.4,1.3),(2.2,-.6,.6),(.7,3.0),260,T,cam))                  # turquoise edge from the right
    L.append(area('kickL',(-5.5,-4.6,1.1),(1.2,-.8,.5),(.5,2.6),95,V,cam))                  # violet edge from the left
    L.append(area('soft',(2.2,-7.2,4.6),(1.7,-.8,.5),(2.6,1.0),120,(1,.93,.97),cam))        # soft box over the camera
    return L
def glow():
    T=(.04,.86,.90)
    return [area('g1',(3.4,2.10,RIS+.03),(3.4,2.34,1.9),(8.4,.08),190,T),area('g2',(1.9,1.30,.10),(1.9,-1.2,.75),(5.2,.14),70,T),area('g3',(-3.4,1.9,.10),(-3.4,2.33,1.6),(5.5,.10),60,T)]
def cam_ray(objs,v):
    for o in objs: o.visible_camera=v
def run(mode,out,scale=1.0,spp=256,gpu=True):
    reset(); s=cycles(spp,int(PW*scale),int(PH*scale),gpu=gpu,bounces=14,transparent=mode.startswith('goods')); world((0,0,0) if mode.endswith('G') else (.010,.004,.026),1)
    S=set_shelf(blank=(mode!='ref')); (glow() if mode.endswith('G') else lights(mode.startswith('pano'))); camera(CAM['loc'],CAM['tgt'],CAM['lens']); allj=[o for c in S['jars'].values() for o in c]
    if mode.startswith('bg'): s.render.resolution_y=int(PH2*scale); s.render.resolution_x=int(PW2*scale); q=bpy.context.scene.camera.data; q.sensor_fit='HORIZONTAL'; q.sensor_width=36*PW2/PW; q.shift_y=SHY
    if mode in('bgA','bgG'): cam_ray(S['goods']+allj,False)
    if mode=='bgB': cam_ray(S['goods'],False); hide(allj)
    if mode.startswith('goods'): cam_ray(S['shelf']+allj,False)
    cd=bpy.context.scene.camera.data
    if not mode.startswith('pano'): cd.dof.use_dof=True; cd.dof.focus_distance=8.1; cd.dof.aperture_fstop=2.2
    if mode.startswith('pano'):
        hide(S['jars'][HERO]); c=bpy.context.scene.camera; c.location=(JX[1],HY,.50 if mode=='pano' else 1.02); c.rotation_euler=(math.pi/2,0,0); c.data.type='PANO'; c.data.panorama_type='EQUIRECTANGULAR'; s.render.resolution_x=int(4096*scale); s.render.resolution_y=int(2048*scale); s.render.image_settings.file_format='OPEN_EXR'; s.render.image_settings.color_depth='16'; s.render.image_settings.exr_codec='DWAA'
    if mode=='layout': json.dump(S['lay'],open(out,'w')); return
    if os.environ.get('OPEXR'): s.render.image_settings.file_format='OPEN_EXR'; s.render.image_settings.color_depth='16'
    if not mode.startswith('pano'): s.view_settings.view_transform=os.environ.get('OPVIEW','Khronos PBR Neutral')
    render(out)
if __name__=='__main__' or 'OPMODE' in globals():
    pass

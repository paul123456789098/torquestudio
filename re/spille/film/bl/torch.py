# the same machine, same camera, glass off and power off: a torch finds fifty years of parts
import sys,os; sys.path.insert(0,os.path.expanduser('~/claude-blend/assets/re_spille/film')); import importlib,cine,mach; importlib.reload(cine); importlib.reload(mach); from mach import *
reset(); newmats(); W,H=E('SP_W',1920),E('SP_H',1080); quality(E('SP_S',96),W,H,E('SP_PC',50),bounces=(6,3,4,5,12)); P=build(rows=(0.,8.6,17.2),keyglow=0.,globeglow=0.); bpy.context.view_layer.update()
for o in list(D.objects):
    if o.type=='LIGHT': D.objects.remove(o)
D.objects.remove(P['bg'][0]); keepm=dict(sp._mats)
g=dict(globals()); src=open(AS+'/inside.py').read(); src=src[src.index("rnd=random.Random(11)"):src.index("finish('inside'")]; I={}; g2={k:v for k,v in g.items()}; exec(compile(src.replace("P={k:[]","PI={k:[]").replace("S=P['st']","S=PI['st']").replace("P['","PI['"),'inside','exec'),g2); PI=g2['PI']
def smooth_metal(n,c,r): return m_chrome(n,r,c,.004,1.5)
def pcbm():
    t=NT('i_pcb'); u=t.obj(); x=t.xyz(u); v=t.comb(t.M('MULTIPLY_ADD',x[0],1/15.4,.5),t.M('MULTIPLY_ADD',x[2],1/29.4,.5)); a=t.img('pcb.png',v); l=t.sep(a.outputs[0]); n=t.noise(t.n('NewGeometry').outputs['Position'],3.,4.); return t.p(Base_Color=t.mix(t.ramp(n,.4,.8,0,.3),a.outputs[0],(.02,.03,.02)),Roughness=t.ramp(n,.3,.7,.24,.42),Coat_Weight=.4,Coat_Roughness=.16,Normal=t.bump(l[1],.012,.6)).m
def ham():
    t=NT('i_ham'); o=t.n('NewGeometry').outputs['Position']; v=t.n('TexVoronoi',{'Vector':o,'Scale':1.6,'Randomness':1.},feature='SMOOTH_F1').outputs[0]; n=t.noise(o,.4,4.); return t.p(Base_Color=t.mix(t.ramp(n,.4,.75,0,.6),(.20,.235,.235),(.11,.12,.115)),Metallic=.55,Roughness=.34,Coat_Weight=.4,Coat_Roughness=.15,Normal=t.bump(v,.10,.8)).m
def resm():
    t=NT('i_res'); o=t.xyz(t.obj()); a=t.M('MULTIPLY',o[1],6.); w=t.n('ValToRGB'); cr=w.color_ramp; cr.interpolation='CONSTANT'; cr.elements[0].color=(.55,.40,.22,1); cr.elements[1].position=.98; cr.elements[1].color=(.55,.40,.22,1)
    for p_,c in ((.18,(.30,.02,.01,1)),(.27,(.55,.40,.22,1)),(.36,(.05,.01,.30,1)),(.45,(.55,.40,.22,1)),(.54,(.60,.20,.01,1)),(.63,(.55,.40,.22,1)),(.80,(.62,.42,.08,1)),(.88,(.55,.40,.22,1))): e=cr.elements.new(p_); e.color=c
    t.i(w,0,t.M('MULTIPLY_ADD',o[1],.8,.5)); return t.p(Base_Color=w.outputs[0],Roughness=.3,Coat_Weight=.6,Coat_Roughness=.08).m
WC=[(.42,.012,.010),(.010,.035,.32),(.62,.36,.02),(.02,.20,.05),(.02,.02,.022),(.55,.53,.48),(.55,.16,.01)]
im={'hammer':ham(),'pcb':pcbm(),'chip':m_plastic('i_chip',(.016,.016,.017),.42,0,.004),'pin':smooth_metal('i_pin',(.72,.71,.68),.22),'capb':m_plastic('i_capb',(.015,.05,.20),.22,.6),'capk':m_plastic('i_capk',(.02,.02,.022),.25,.5),'alu':smooth_metal('i_alu',(.80,.80,.80),.25),'relay':m_plastic('i_rel',(.50,.42,.24),.25,.6),'led':m_plastic('i_led',(.40,.015,.010),.12,1.),'nylon':m_plastic('i_nyl',(.62,.59,.50),.38),'brass':smooth_metal('i_br',(.80,.56,.24),.2),'copper':smooth_metal('i_cu',(.72,.26,.10),.2),'steel':smooth_metal('i_st',(.58,.58,.57),.27),'black':m_plastic('i_bk',(.012,.012,.013),.4),'grey':m_plastic('i_gr',(.24,.25,.26),.4,.2),'globe':m_plastic('i_gb',(.55,.50,.40),.08,1.),'tape':m_plastic('i_tp',(.58,.38,.07),.34,.3),'res':resm(),'gold':smooth_metal('i_go',(.90,.62,.24),.14)}
for k,L in PI.items():
    for o in L:
        for s in o.material_slots:
            n=s.material.name.split('.')[0] if s.material else ''
            m=im.get(n) or (m_plastic('i_'+n,WC[int(n[1])],.34,.4) if n[:1]=='w' and n[1:].isdigit() else None)
            if m: im[n]=m; s.link='OBJECT'; s.material=m
# the blue lead used to run right across the tape of 2012: lift it
bpy.context.view_layer.update()
for k,L in PI.items():
    for o in L:
        if o.type in('MESH','CURVE') and any((s.material and s.material.name.startswith('i_w1')) for s in o.material_slots):
            b=[o.matrix_world@Vector(c) for c in o.bound_box]; x0,x1,z0=min(v.x for v in b),max(v.x for v in b),min(v.z for v in b)
            if x0>12 and z0<-2: print('LEAD',o.name,[round(v,1) for v in (x0,x1,z0,max(v.z for v in b))]); o.location.z+=3.6
# label tape, embossed white letters, one for every date
def dymo(txt,x,y,z,rot,col,h=2.9,tilt=0.):
    e=link(D.objects.new('dy',None)); tx=text('dt',txt,h*.74,.05,'albert-800.ttf',mat=m_plastic('dyw',(.78,.77,.73),.5),bev=.03); w_=tx.dimensions.x+h*.8; tp=slab('tp',rr(w_,h,.10,3),.06,.015,y=0,mat=m_plastic('dy'+txt,col,.42,.12)); tp.parent=e; tx.parent=e; tx.location=(0,-.085,0); e.location=(x,y,z); e.rotation_euler=(tilt,rot,0); return e
dymo('1972',-26.6,-7.9,16.95,-.03,(.42,.012,.010)); dymo('1977',27.6,-9.45,13.2,.02,(.010,.035,.30),3.1); dymo('2010',26.4,-10.25,5.0,-.04,(.02,.17,.05)); dymo('2012',29.0,-7.15,-6.1,.03,(.02,.02,.024))
pillar()
w=D.worlds.new('w'); C.scene.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.012,.018,.035,1); w.node_tree.nodes['Background'].inputs[1].default_value=.05
camera((-46,-190,12),(-2.5,-12,-20.),57,2.4,(4,-12,2),54.,9,1.,.3) if E('SP_V',0) else camera((-66,-160,8),(-22.5,-12,1.),57,2.2,(4,-12,2),54.,9,1.,.3); M_=E('SP_M','grid'); T_=E('SP_TAG','torch')
if M_=='amb':   # what little the hall gives, through the dark
    lamp('a1',(-235,-40,52),(.42,.62,1.),26000,kind='AREA',size=(50,150),tgt=(-20,-10,4)); lamp('a2',(10,-150,165),(1.,.80,.60),16000,kind='AREA',size=(170,26),tgt=(0,-18,-4)); lamp('a3',(210,-120,10),(1.,.42,.16),12000,kind='AREA',size=(40,150),tgt=(30,-10,0)); shoot(FO+'/'+T_+'_amb',None,E('SP_X',0.))
else:
    L=lamp('t',(0,-62,0),(1.,.90,.74),260000,r=1.5); XS=[-40+i*80/6. for i in range(7)]; ZS=[-22,-6,10,26]
    if M_=='full': lamp('f',(-20,-120,20),(1.,.90,.74),620000,kind='AREA',size=(110,50),tgt=(0,-5,2)); D.objects.remove(L); shoot(FO+'/'+T_+'_full',None,E('SP_X',0.))
    else:
        import time; t0=time.time()
        for n in [int(v) for v in E('SP_I','0').split(',')] if E('SP_I','')!='' else range(28):
            p=FO+f'/{T_}/{n:02d}'; 
            if os.path.exists(p+'.jpg') or os.path.exists(p+'.exr'): continue
            if time.time()-t0>E('SP_LIM',1e9)-12.: raise Exception('more')
            os.makedirs(os.path.dirname(p),exist_ok=True); L.location=(XS[n%7]+6,-62,ZS[n//7]-6); shoot(p,None,E('SP_X',0.))

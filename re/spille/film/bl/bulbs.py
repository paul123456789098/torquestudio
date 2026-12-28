# four coloured lamps on the roof of the machine, one for each stake; every filament is its own light group
import sys,os; sys.path.insert(0,os.path.expanduser('~/claude-blend/assets/re_spille/film')); import importlib,cine,mach; importlib.reload(cine); importlib.reload(mach); from mach import *
reset(); newmats(); W,H=E('SP_W',1920),E('SP_H',1080); quality(E('SP_S',128),W,H,E('SP_PC',50),bounces=(14,3,7,14,24)); GR=['b0','b1','b2','b3','amb']
for g in GR: C.view_layer.lightgroups.add(name=g)
CO=[COLS[0],COLS[2],COLS[3],COLS[4]]; TX=['25 øre','50 øre','1 kr.','2 kr.']; brass=m_chrome('brs',.13,(.80,.56,.24),.004,2.); dark=m_chrome('brd',.24,(.42,.29,.13),.006,2.); nick=m_chrome('nik',.10,(.70,.70,.70),.003,2.)
def coloured(i,c):
    """thin glass dipped in lacquer; lets the lamp out for everything but the lens"""
    t=NT(f'cg{i}'); o=t.obj(); n=t.noise(o,.55,3.); s=t.noise(o,2.2,5.,.7); z=t.xyz(o)[2]; col=tuple(.10+.90*x**.62 for x in c); cc=t.mix(t.ramp(n,.3,.7,0,.5),col,tuple(x**1.35 for x in col)); g=t.n('BsdfGlass',{'Color':cc,'Roughness':t.ramp(s,.5,.8,.0,.10),'IOR':1.48,'Normal':t.bump(n,.10,.35)}); tr=t.n('BsdfTransparent',{0:tuple(min(1,x*1.05) for x in col)}); lp=t.n('LightPath'); k=t.M('ADD',lp.outputs['Is Shadow Ray'],lp.outputs['Is Diffuse Ray'],clamp=True); m=t.n('MixShader',{0:k,1:g.outputs[0],2:tr.outputs[0]}); t.i(t.o,0,m.outputs[0]); return t.m
def fila(i):
    t=NT(f'fl{i}'); return t.p(Base_Color=(.05,.05,.05),Metallic=1.,Roughness=.3,Emission_Color=(1.,.60,.24),Emission_Strength=E('SP_FE',420.)).m
clear=NT('clr'); clear.p(Base_Color=(1,1,1),Transmission_Weight=1.,Roughness=0.,IOR=1.5); clear=clear.m
def bulb(i,x,y,rz,k=1.):
    c=CO[i]; O=[]; R=3.15
    prof=[(1.30,0),(1.30,.55),(1.36,1.1),(1.62,2.0),(2.10,3.0),(2.62,3.95),(2.98,4.95),(3.13,5.9),(3.10,6.8),(2.86,7.75),(2.42,8.55),(1.78,9.2),(1.0,9.6),(0,9.74)]
    def dense(p,m=7):
        P_=[Vector((a,b,0)) for a,b in p]; out=[]
        for j in range(len(P_)-1):
            p0=P_[max(0,j-1)]; p1,p2=P_[j],P_[j+1]; p3=P_[min(len(P_)-1,j+2)]
            for q in range(m): t=q/m; v=.5*((2*p1)+(p2-p0)*t+(2*p0-5*p1+4*p2-p3)*t*t+(3*p1-p0-3*p2+p3)*t*t*t); out.append((max(0,v.x),v.y))
        return out+[p[-1]]
    a=dense(prof); a[-1]=(0,a[-1][1]); inn=[(max(0,r-.075),z-.03) for r,z in a]; inn[-1]=(0,a[-1][1]-.075)
    o=lathe('gl',a,96,(0,0,0),'Z',coloured(i,c),70); O.append(o); o2=lathe('gi',inn,96,(0,0,0),'Z',None,70); o2.data.flip_normals(); o2.data.materials.append(o.data.materials[0]); O.append(o2)
    st=lathe('stem',[(0,0),(.95,0),(.92,.5),(.55,1.3),(.36,2.4),(.30,3.4),(.42,3.75),(.36,4.05),(0,4.15)],48,(0,0,0),'Z',clear,60); O.append(st)
    A=[(-1.05,0,6.1),(-.55,.35,6.55),(0,.5,6.35),(.55,.35,6.55),(1.05,0,6.1)]
    for p in (A[0],A[4]): O.append(tube('lw',[(p[0]*.20,0,3.4),(p[0]*.55,0,4.6),(p[0],0,6.0),(p[0],p[1],p[2]+.04)],.028,nick,4,True))
    for p in A[1:4]: O.append(tube('sw',[(0,0,4.1),(p[0]*.6,p[1]*.6,5.4),p],.014,nick,3,True)); O.append(sphere('sb',.05,p,nick,12,8))
    pts=[]; seg=46
    for s in range(4):
        q0,q1=Vector(A[s]),Vector(A[s+1]); d=(q1-q0); up=Vector((0,0,1)); sd=d.cross(up).normalized(); uu=sd.cross(d).normalized(); tn=15
        for j in range(tn*10): f=j/(tn*10); an=f*tn*2*math.pi; sg=-math.sin(f*math.pi)*.10; pts.append(tuple(q0+d*f+sd*math.cos(an)*.062+uu*math.sin(an)*.062+up*sg))
    f=tube('fil',pts,.0165,fila(i),2); f.lightgroup=f'b{i}'; f.visible_shadow=False; O.append(f)
    # brass cap with rolled thread, in a turned socket
    th=[(1.42,-3.2)]; 
    for j in range(5): z=-3.0+j*.58; th+=[(1.38,z),(1.52,z+.14),(1.56,z+.27),(1.52,z+.40),(1.38,z+.52)]
    th+=[(1.40,.0),(1.44,.12),(1.40,.24),(1.30,.30)]; O.append(lathe('cap',th,72,(0,0,0),'Z',brass,60)); O.append(lathe('skt',[(1.75,-4.4),(1.75,-1.55),(1.85,-1.40),(2.02,-1.36),(2.12,-1.45),(2.12,-3.2),(2.35,-3.6),(3.1,-3.95),(3.2,-4.1),(3.2,-4.5)],96,(0,0,0),'Z',nick,40))
    e=link(D.objects.new('B',None)); 
    for q in O: q.parent=e
    e.location=(x,y,4.5); e.rotation_euler=(rnd_.uniform(-.02,.02),rnd_.uniform(-.02,.02),rz)
    lamp(f'l{i}',(x,y,4.5+6.3),tuple(min(1,.06+x_*1.) for x_ in c),2600,r=.9,grp=f'b{i}')
    # enamel tag in front
    tg=slab('tag',rr(5.6,2.5,.32,8),.16,.05,y=0,mat=m_plastic('tg',(.80,.77,.68),.18,.8)); tg.rotation_euler=(math.radians(-24),0,0); tx=text('tt',TX[i],1.42,.03,'albert-800.ttf',mat=m_plastic('ti',(.006,.012,.05),.3),y=0); tx.location=(0,-.18,0); pr=link(D.objects.new('T',None)); tg.parent=pr; tx.parent=pr; tx.rotation_euler=(math.radians(-24),0,0); pr.location=(x,y-4.9,1.45)
    for s in (-1,1): q=lathe('ts',[(0,.10),(.13,.10),(.2,.05),(.22,0),(.22,-.1)],20,(0,0,0),'Y',nick,40); q.location=(s*2.45,-.17,0); q.parent=pr; q.rotation_euler=(math.radians(-24),0,0)
rnd_=random.Random(3); YS=[25.,14.,5.,-3.]; CAM=(-12.,-60.,12.5); XS=[CAM[0]+(y-CAM[1])*(.035+(u-.5)*2*27/70) for u,y in zip((.405,.560,.725,.905),YS)]
for i in range(4): bulb(i,XS[i],YS[i],rnd_.uniform(-.6,.6))
top=box('top',(260,60,3),(20,8,-1.5),.6,4,m_teak('tk',1.0)); boxuv(top); box('bk',(260,6,30),(20,41,-16),.6,4,m_plastic('bb',(.012,.012,.014),.4))
def emat(n,c,s): t=NT(n); return t.p(Base_Color=tuple(x*.3 for x in c),Roughness=.2,Emission_Color=c,Emission_Strength=s).m
for r in range(3):
    for i in range(5): y=330+r*170; x=-215+i*88+r*36-r*i*6; z=52+16*math.cos((i-2)*.7)+r*24; s=sphere('pd',9.,(x,y,z),emat(f'pd{r}{i}',COLS[i],2.6),40,20); s.lightgroup='amb'
lamp('k',(-60,60,46),(.42,.62,1.),5200,grp='amb',kind='AREA',size=(20,60),tgt=(0,8,8)); lamp('w',(70,-40,60),(1.,.72,.46),2600,grp='amb',kind='AREA',size=(50,14),tgt=(4,8,6)); lamp('t',(0,10,80),(1.,.82,.62),1500,grp='amb',kind='AREA',size=(90,14),tgt=(4,8,0))
w=D.worlds.new('w'); C.scene.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.010,.016,.034,1); w.node_tree.nodes['Background'].inputs[1].default_value=.25; w.lightgroup='amb'
camera(CAM,(CAM[0]+68*.035,8,8.2),70,E('SP_N',3.4),(9,6.,9),54.,9,1.,.3); tag=E('SP_TAG','bulbs'); shoot(FO+'/'+tag,GR if E('SP_G',0) else None,E('SP_X',0.))

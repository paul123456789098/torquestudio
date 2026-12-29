# every shot of the film. SHOT=name picks one; what is already on disk is skipped, the clock is watched
import os,sys,time,math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else os.path.expanduser('~/claude-blend/assets/re_undergrove/film'))
import numpy as np
F=os.path.expanduser('~/claude-blend') if sys.platform=='darwin' else '/home/claude/work/mac'; OUT_=F+'/out/re_undergrove/film'
def E_(k,d): v=os.environ.get(k); return type(d)(v) if v is not None else d
SHOT=E_('SHOT','t1'); W=E_('W',1920); SPP=E_('SPP',48); THR=E_('THR',.03); STEP=E_('STEP',1); Q=E_('Q',1.); PRE=E_('PRE',''); DL=E_('DEADLINE',0.)
HERE=os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else os.path.expanduser('~/claude-blend/assets/re_undergrove/film')
PL=__import__('json').load(open(HERE+'/plan.json')) if os.environ.get('PLAN') else {}   # moments between the marks, closer together where more goes past
FRN=dict(t1=66,cave=20,cellar=13,row=57,tray=13,turn=36); TURN=(.334,.674,.112,.925)   # left, right, bottom, top of the part of the frame that turns
STILL=dict(chalk=('cellar',12),hero=('t1',0),hero2=('t1',0),crown=('t1',24),cavelg=('cave',11),under=('under',0),row0=('row',4),row1=('row',14),row2=('row',24),row3=('row',34),row4=('row',44),traylg=('tray',12),dusk=('dusk',0),cel0=('cellar',12),cel1=('cellar',12),cel2=('cellar',12))
def order(n,st):
    o=[]
    for s in(8,4,2,1):
        if s<st: break
        o+=[f for f in range(0,n,s) if f not in o]
    return o
def want():
    if SHOT in STILL: return [(STILL[SHOT][1],f'{OUT_}/{PRE}{SHOT}.exr')]
    if SHOT in PL:
        TM=PL[SHOT]; lo,hi=E_('LO',-1.),E_('HI',1e9); no={float(x) for x in os.environ.get('SKIP','').split(',') if x}; rank=lambda t:(0 if t%8==0 else 1 if t%4==0 else 2 if t%2==0 else 3 if t%1==0 else 4 if t%.5==0 else 5,t); return [(j,f"{OUT_}/{PRE}{SHOT}{os.environ.get('TAG','')}@{t:07.3f}.exr") for j,t in sorted(enumerate(TM),key=lambda q:rank(q[1])) if lo<=t<hi and t not in no and not(os.environ.get('INT')=='0' and t%1==0) and not(os.environ.get('INT')=='1' and t%1)]
    fr=os.environ.get('FR'); L=[int(x) for x in fr.split(',')] if fr else order(FRN[SHOT],STEP); return [(f,f'{OUT_}/{PRE}{SHOT}_{f:03d}.exr') for f in L]
SINCE=E_('SINCE',0.)   # a frame shot before this moment is out of date and is shot again under its own name
JOB=[(f,p) for f,p in want() if not os.path.exists(p) or os.path.getmtime(p)<SINCE or os.environ.get('MASK')]
if os.environ.get('REV'): JOB=JOB[::-1]
if not JOB: print(SHOT,'nothing left',flush=True)
else:
    from parts import *
    from mathutils import Quaternion
    LG=SHOT in('cavelg','cel0','cel1','cel2','chalk','traylg'); BASE=STILL[SHOT][0] if SHOT in STILL else 't1' if SHOT=='turn' else SHOT; sc=reset(); TT=PL.get(SHOT) or [float(f) for f in range(FRN.get(BASE,1))]
    def aim(o,f,p,t,up=(0,1,0),focus=None,fstop=None):
        """camera by position, target and a chosen up, so that it can look straight down"""
        p,t=np.array(p,float),np.array(t,float); fw=nz((t-p)[None])[0]; r=nz(np.cross(fw,np.array(up,float))[None])[0]; u=np.cross(r,fw); M=Matrix([[*B(r)],[*B(u)],[*B(-fw)]]).transposed(); o.location=Vector(B(p)); q=M.to_quaternion()
        if o.get('lq'): l=Quaternion(o['lq']); q=q if q.dot(l)>=0 else -q
        o['lq']=list(q); o.rotation_quaternion=q; d=o.data.dof
        if fstop: d.aperture_fstop=fstop/1000.
        if focus is not None: d.focus_distance=float((np.array(focus,float)-p)@fw)
        o.keyframe_insert('location',frame=f); o.keyframe_insert('rotation_quaternion',frame=f); d.keyframe_insert('aperture_fstop',frame=f); d.keyframe_insert('focus_distance',frame=f)
    def spline(K,u):
        """through the marks with a soft start and a soft landing"""
        K=np.array(K,float); t=K[:,0]; m=np.zeros_like(K); m[1:-1]=(K[2:]-K[:-2])/(t[2:]-t[:-2])[:,None]; m[0]=(K[1]-K[0])/(t[1]-t[0]); m[-1]=(K[-1]-K[-2])/(t[-1]-t[-2]); i=int(np.clip(np.searchsorted(t,u,'right')-1,0,len(t)-2)); h=t[i+1]-t[i]; s=(u-t[i])/h; return (2*s**3-3*s**2+1)*K[i]+(s**3-2*s**2+s)*h*m[i]+(-2*s**3+3*s**2)*K[i+1]+(s**3-s**2)*h*m[i+1]
    lens=42.
    if BASE=='t1':
        import take1 as T1
        S=T1.build(Q,1.); cam=camera((0,46,600),(0,112,0),42,3.2,(0,95,26),W,int(W*9/16)); us,L=T1.flow_steps(T1.N1,TT if SHOT in PL else None)
        if SHOT=='turn':
            # the can in your hand: everything holds still but the can and what grows in it, ten degrees a frame
            for f in range(-1,38): T1.pose(S,f,us[0]); K_=S['can']['can']; K_.rotation_euler=(0,0,math.radians(10*f)); K_.keyframe_insert('rotation_euler',frame=f)
            rr=sc.render; rr.use_border=rr.use_crop_to_border=True; rr.border_min_x,rr.border_max_x,rr.border_min_y,rr.border_max_y=TURN
        else:
            for f in range(len(us)): T1.pose(S,f,us[f])
    elif BASE in('cave','under'):
        import cave as C
        ls=C.build(Q,True if SHOT=='cavelg' else [1],BASE=='under'); cam=camera((0,27,196),(0,25,0),lens,11.,(13,20,3),W,int(W*9/16))
        if BASE=='cave':
            K=[(0,-9,88,184,-7,84,0),(5,-6,58,189,-5,56,0),(11,0,27,196,0,25,0),(16,2,11.5,199,2,10.5,0),(19,2,4.6,200,2,4.2,0)]
            for f,t_ in enumerate(TT): k=spline(K,t_); aim(cam,f,k[1:4],k[4:7],focus=(13,k[2]-6,3),fstop=11.)
        else: aim(cam,0,(3,-11,176),(8,-3.5,0),focus=(13,-10,3),fstop=9.)
        LG and C.groups(ls)
    elif BASE=='cellar':
        import cellar as C
        sc.cycles.transmission_bounces=12; sc.cycles.max_bounces=14; st=dict(cel0=(.62,1.),cel1=(.22,.45),cel2=(.0,.04)).get(SHOT,(.62,1.)); ls=C.build(st[0],Q,st[1],SHOT=='chalk'); cam=camera((0,196,760),(0,170,-90),lens,2.8,(C.VX,150,0),W,int(W*9/16)); V=C.VX
        if not LG:
            for n,o in ls:
                if n in('sunA','sunB','back'): o.hide_render=True
        K=[(0,V-6,120,62,V,118,-90),(4,V-26,132,196,V-14,128,-90),(8,V-74,166,470,V-66,152,-90),(12,0,196,760,0,170,-90)]
        for f,t_ in enumerate(TT): k=spline(K,t_); aim(cam,f,k[1:4],k[4:7],focus=(V,150,24),fstop=2.8)
        LG and C.groups(ls)
    elif BASE=='row':
        import row as R
        R.build(Q,1.); cam=camera((0,60,400),(0,70,0),lens,3.2,(0,80,26),W,int(W*9/16)); c4=R.STEP*2
        for f,t_ in enumerate(TT):
            i=(t_-4)/10.
            if i<=4: o,t=R.rig(i); aim(cam,f,o,t,focus=R.STEP*(i-2)+np.array([-8,80,26]),fstop=3.2)
            else:
                # after the last can: up and over, until its lid fills the frame
                o,t=R.rig(4.); d=o-R.rig(3.)[0]; e=(t_-44)/12.; a=nz((o-t)[None])[0]; K=[(0,*o,*t,0,1,0),(.45,*(c4+[-78,214,292]),*(c4+[-18,112,8]),0,1,-.10),(.80,*(c4+[-12,274,108]),*(c4+[0,150,4]),0,.62,-.72),(1.,*(c4+[0,262,3]),*(c4+[0,150,0]),0,.02,-1)]; k=spline(K,e); aim(cam,f,k[1:4],k[4:7],k[7:10],focus=c4+np.array([0,80+72*min(1,e*1.6),26*(1-min(1,e*1.6))]),fstop=3.2+2.4*min(1,e*1.4))
    elif BASE=='tray':
        import tray as Y
        MIX=[1,2,3,4,5,1,2,3,4,5,1,2]
        if LG: ls=Y.build(Q,0,(-1,0,1)); Y.groups(ls)
        else: ls=Y.build(Q,MIX,(0,))
        cam=camera((6,640,96),(6,-20,6),lens,5.6,(Y.CX,28,0),W,int(W*9/16)); x,z=Y.SLOTS[4]; K=[(0,x,140,z+2,x,30,z,0,.02,-1),(4,x-22,232,z+22,x-19,24,z+2,0,.03,-1),(8,x-78,430,z+64,x-76,4,z+5,0,.10,-1),(12,6,640,96,6,-20,6,0,.14,-1)]
        for f,t_ in enumerate(TT): k=spline(K,t_); aim(cam,f,k[1:4],k[4:7],k[7:10],focus=(k[1],29,k[3]-20),fstop=5.6)
    elif BASE=='dusk':
        import dusk as U
        U.build(Q,1.); cam=camera((-98,40,560),(-98,92,0),lens,2.8,(0,70,18),W,int(W*9/16)); aim(cam,0,(-98,40,560),(-98,92,0),focus=(0,70,18),fstop=2.8)
    for a in D.actions:
        try: fc=a.fcurves
        except Exception: fc=[c for l in a.layers for s in l.strips for b in s.channelbags for c in b.fcurves]
        for c in fc:
            for k in c.keyframe_points: k.interpolation='LINEAR'
    if (SHOT not in STILL and SHOT!='turn') or SHOT=='dusk' or SHOT=='under':
        import json; cj=[]
        for f in range(len(TT) if SHOT in PL else FRN.get(BASE,1)): sc.frame_set(f); m=cam.matrix_world; ax=lambda i:[round(float(x),6) for x in (m.col[i][0],m.col[i][2],-m.col[i][1])]; cj.append(dict(p=[round(float(x),4) for x in(m.col[3][0],m.col[3][2],-m.col[3][1])],r=ax(0),u=ax(1),f=[-x for x in ax(2)],a=round(cam.data.dof.aperture_fstop*1000,3),s=round(cam.data.dof.focus_distance,3)))
        json.dump(cj,open(f'{OUT_}/cam_{BASE}{"@" if SHOT in PL else ""}.json','w'))
    if LG: bpy.context.scene.view_layers[0].lightgroups.add(name='amb'); sc.world.lightgroup='amb'
    if SHOT=='chalk': rr=sc.render; rr.use_border=rr.use_crop_to_border=True; rr.border_min_x,rr.border_max_x,rr.border_min_y,rr.border_max_y=.08,.46,.70,.86
    if os.environ.get('BORDER'): rr=sc.render; rr.use_border=rr.use_crop_to_border=True; rr.border_min_x,rr.border_max_x,rr.border_min_y,rr.border_max_y=(float(x) for x in os.environ['BORDER'].split(','))
    if os.environ.get('MASK'):
        # how far each thing would give way to a hand or to the wind
        K_=lambda n,f:(lambda m:m.done(m.n('Emission',{0:f(m),1:1.})))(Mat(n)); blk=K_('mk0',lambda m:(0,0,0,1)); base=0. if BASE=='t1' else -121.; hgt=lambda m:m.ramp(m.math('ADD',m.n('SeparateXYZ',{0:m.pos()}).outputs[2],-base),158. if BASE=='t1' else 122.,228.,0.,.55); mp=K_('mk1',lambda m:m.mul(m.n('CombineXYZ',{0:1.,1:1.,2:1.}).outputs[0],hgt(m))); mg=K_('mk2',lambda m:m.mul(m.n('CombineXYZ',{0:1.,1:1.,2:1.}).outputs[0],m.math('POWER',m.attr('k').outputs[0],1.6)))
        for o in list(D.objects):
            if o.type=='LIGHT': o.hide_render=True
            if o.type!='MESH': continue
            n=o.name; o.data.materials.clear(); o.data.materials.append(mg if n.startswith('grass') and n[5:7].isdigit() else mp if n.startswith('pl') and n[2:3].isdigit() and len(n)==3 else blk)
        w_=sc.world; w_.node_tree.links.clear(); [setattr(x.inputs[1],'default_value',0.) for x in w_.node_tree.nodes if x.type=='BACKGROUND']; sc.cycles.max_bounces=0; f,p=JOB[0]; sc.render.resolution_x=W; sc.render.resolution_y=int(round(W*9/16)); sc.frame_set(f); out(OUT+f'/mask_{SHOT}.exr',SPP,0.,denoise=False); JOB=[]
    r=sc.render; r.resolution_x=W; r.resolution_y=int(round(W*9/16)); t_=float(os.environ.get('PER','14')); done=0; log(SHOT,'built, to render:',len(JOB))
    for f,p in JOB:
        if DL and time.time()+t_*1.15>DL: print('time is up before',f,flush=True); break
        t=time.time(); sc.frame_set(f); q_=p+'.part.exr' if not MAC else os.path.join(__import__('tempfile').gettempdir(),'undergrove_%d.exr'%os.getpid()); out(q_,SPP,THR,passes=('z','n','alb') if LG else ('z','v'))
        if not MAC: os.replace(q_,p)
        else:
            try: shrink(q_,p+'.part.exr'); [os.replace(p+'.part'+e,p[:-4]+e) for e in('.exr','.npz') if os.path.exists(p+'.part'+e)]; os.remove(q_)
            except Exception as x_: print('KEPT WHOLE',repr(x_)[:300],flush=True); __import__('shutil').move(q_,p)
        d=time.time()-t; t_=max(d,t_*.5+d*.5) if done else d; done+=1; open(OUT_+'/times.txt','a').write(f'{os.path.basename(p)} {W} {SPP} {d:.1f}\n')
    print(SHOT,'done',done,'of',len(JOB),flush=True)

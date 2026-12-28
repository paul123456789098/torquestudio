# camera numbers of the upright film
import sys,json,os; w=sys.argv[1:]; sys.argv=['x']; os.environ['FJOB']='1'
import up; from up import *
O='/home/claude/work/film/out/'
def cam_(cam): return [round(cam.data.lens/100,5),round(cam.data.lens/100/(cam.data.dof.aperture_fstop*10),6),round(cam.data.dof.focus_distance,5)]
def PV(S,M=None):
    S.sc.render.resolution_x,S.sc.render.resolution_y=RX,RY; bpy.context.view_layer.update(); m=S.cam.calc_matrix_camera(bpy.context.evaluated_depsgraph_get(),x=RX,y=RY)@S.cam.matrix_world.inverted(); m=m@M if M is not None else m; return [round(x,6) for r in m for x in r]
def save(n,d): json.dump(d,open(O+'mp_'+n+'.json','w'),separators=(',',':')); print('>>',n,os.path.getsize(O+'mp_'+n+'.json'))
T=dict(spp=1,rx=72,ry=156,gpu=False,q=.1)
if 'v' in w:
    import b; EM=lambda *a,**k:b.link(b.bpy.data.objects.new('x',None)); b.SP.build=EM; b.SP.spray=lambda *a,**k:None; b.Set.reg=lambda s,o:None; S=b.Set(1,72,156,q=.12); S.hang=lambda t:None; R=[]
    for f in range(b.NF): d=up.frame('b',b,S,f); R.append(dict(m=PV(S,S.root.matrix_world),l=round(d['lift'],5),k=cam_(S.cam),t=round(d['t'],4)))
    save('v',R)
if 's' in w:
    m,S=up.start('sh',T); R={}
    for f in list(range(13))+list(range(20,53)): d=up.frame('sh',m,S,f); bpy.context.view_layer.update(); R[f]=dict(m=PV(S,S.root.matrix_world),g=PV(S,S.tag.matrix_world),l=round(d['lift'],5),k=cam_(S.cam))
    save('s',R)
if 'l' in w:
    m,S=up.start('ln',T); R=[]
    for f in range(47): up.frame('ln',m,S,f); R.append(dict(m=PV(S),l=0,k=cam_(S.cam)))
    save('l',dict(f=R,pit=m.PIT,n=m.NLOOP))
if 'u' in w:
    m,S=up.start('sun',T); R=[]
    for f in range(m.NF): up.frame('sun',m,S,f); R.append(dict(m=PV(S),l=0,k=cam_(S.cam)))
    save('u',dict(f=R,jar=[m.JX,0,0],yw=m.YW))
if 'c' in w:
    m,S=up.start('ai',T); up.frame('ai',m,S,0); m0=PV(S); k0=cam_(S.cam); R=[]
    for f in range(100,116): up.frame('ai',m,S,f); R.append(dict(m=PV(S),l=0,k=cam_(S.cam)))
    save('c',dict(m=m0,k=k0,P=m.P,box=[m.BW,m.BH,m.BZ],n=m.NF,b=R))
if 'r' in w:
    m,S=up.start('rc',T); up.frame('rc',m,S,19); P=[]
    for l_ in m.LEN: s_,y,z=m.path(l_,46); P.append([round(float(v),4) for q in zip(s_,y,z) for v in q])
    save('r',dict(pv=PV(S),p=P,w=m.PWD,len=[round(x,4) for x in m.LEN],k=cam_(S.cam)))
if 'f' in w:
    T['fin']=True; m,S=up.start('sh',T); R=[]
    for f in range(60,86): up.frame('sh',m,S,f); R.append(dict(m=PV(S),l=0,k=cam_(S.cam),e=[round(v,4) for v in S.cam.location]))
    save('f',dict(f=R,pos=S.pos))

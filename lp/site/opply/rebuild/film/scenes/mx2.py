# camera numbers of the other scenes
import sys,json; w=sys.argv[1:]; sys.argv=['x']; import os
def cam_(cam): return [round(cam.data.lens/100,5),round(cam.data.lens/100/(cam.data.dof.aperture_fstop*10),6),round(cam.data.dof.focus_distance,5)]
def PVm(S,bpy):
    S.sc.render.resolution_x,S.sc.render.resolution_y=1920,1050; bpy.context.view_layer.update(); return [round(x,6) for r in S.cam.calc_matrix_camera(bpy.context.evaluated_depsgraph_get(),x=1920,y=1050)@S.cam.matrix_world.inverted() for x in r]
O='/home/claude/work/film/out/'
def save(n,d): json.dump(d,open(O+'m_'+n+'.json','w'),separators=(',',':')); print('>>',n,os.path.getsize(O+'m_'+n+'.json'))
for n in w:
    if n=='l':
        import ln; S=ln.Line(dict(spp=1,rx=192,ry=105,gpu=False,q=.1)); R=[]
        for f in range(47): ln.frame(S,f); R.append(dict(m=PVm(S,ln.bpy),l=0,k=cam_(S.cam)))
        save('l',dict(f=R,pit=ln.PIT,n=ln.NLOOP))
    if n=='u':
        import sun; S=sun.Sun(dict(spp=1,rx=192,ry=105,gpu=False,q=.1)); R=[]
        for f in range(sun.NF): sun.frame(S,f); R.append(dict(m=PVm(S,sun.bpy),l=0,k=cam_(S.cam)))
        save('u',dict(f=R,jar=[1.42,0,0],yw=sun.YW))
    if n=='c':
        import ai; S=ai.Hall(dict(spp=1,rx=192,ry=105,gpu=False)); ai.frame(S,0); m0=PVm(S,ai.bpy); k0=cam_(S.cam); R=[]
        for f in range(100,100+ai.NB): ai.frame(S,f); R.append(dict(m=PVm(S,ai.bpy),l=0,k=cam_(S.cam)))
        save('c',dict(m=m0,k=k0,P=ai.P,box=[ai.BW,ai.BH,ai.BZ],n=ai.NF,b=R))
    if n=='r':
        import rc; S=rc.Till(dict(spp=1,rx=192,ry=105,gpu=False)); d=rc.info(S); d['k']=cam_(S.cam); save('r',d)
    if n=='f':
        import sh; S=sh.Shelf(dict(spp=1,rx=192,ry=105,gpu=False,q=.1,fin=True)); R=[]
        for f in range(60,60+sh.NZ): sh.frame(S,f); R.append(dict(m=PVm(S,sh.bpy),l=0,k=cam_(S.cam),e=[round(v,4) for v in S.cam.location]))
        save('f',dict(f=R,pos=S.pos))

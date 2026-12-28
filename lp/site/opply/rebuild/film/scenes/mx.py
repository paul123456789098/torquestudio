# matrices of the camera and the jar for every frame of both takes, for the page. No rendering
import sys,json; w=sys.argv[1:]; sys.argv=['x']; import os
import numpy as np
def fl(M): return [round(x,6) for r in M for x in r]
def cam_(cam): return [round(cam.data.lens/100,5),round(cam.data.lens/100/(cam.data.dof.aperture_fstop*10),6),round(cam.data.dof.focus_distance,5)]
def coc(cam,d):
    """blur circle at distance d as part of the frame width"""
    f=cam.data.lens/1000*10; N=cam.data.dof.aperture_fstop*10; s=cam.data.dof.focus_distance   # 1 unit = 10 cm, so the lens in units is mm/100
    fu=cam.data.lens/100; A=fu/N; return abs(A*fu*(d-s)/(d*(s-fu)))/.36
out={}
if 'b' in w:
    import b; SP=b.SP; EM=lambda *a,**k:b.link(b.bpy.data.objects.new('x',None)); SP.build=EM; SP.spray=lambda *a,**k:None
    b.Set.reg=lambda s,o:None; S=b.Set(1,192,105,q=.12); S.hang=lambda t:None; R=[]
    for f in range(b.NF):
        d=b.frame(S,f); m=b.matrices(S,f); c=S.cam; p=c.matrix_world.translation; L_=b.V3((0,0,.39+d['lift'])); R.append(dict(m=m,l=round(d['lift'],5),k=cam_(c),t=round(d['t'],4)))
    out['v']=R; json.dump(R,open('/home/claude/work/film/out/m_v.json','w'))
if 's' in w:
    import sh; S=sh.Shelf(dict(spp=1,rx=192,ry=105,gpu=False,q=.12)); R={}
    for f in list(range(13))+list(range(20,53)):
        d=sh.frame(S,f); m=sh.matrices(S,f); c=S.cam; p=c.matrix_world.translation; L_=sh.V3((0,0,.39+d['lift'])); R[f]=dict(m=m['jar'],g=m['tag'],l=round(d['lift'],5),k=cam_(c))
    json.dump(R,open('/home/claude/work/film/out/m_s.json','w'))

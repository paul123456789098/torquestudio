# type drawn from the outlines of the brand face: paths for cairo and loops for solid letters
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
import os,numpy as np
H=os.path.dirname(os.path.abspath(__file__)); _f={}
def font(k='hb'):
    if k not in _f: t=TTFont(f'{H}/{k}.ttf'); _f[k]=(t,t.getGlyphSet(),t.getBestCmap(),t['hmtx'],_kern(t))
    return _f[k]
def _kern(t):
    out={}
    try:
        g=t['GPOS'].table
        for l in g.LookupList.Lookup:
            for s in l.SubTable:
                if s.LookupType==9: s=s.ExtSubTable
                if s.LookupType!=2: continue
                cov=s.Coverage.glyphs
                if s.Format==1:
                    for a,ps in zip(cov,s.PairSet):
                        for r in ps.PairValueRecord: out.setdefault((a,r.SecondGlyph),r.Value1.XAdvance if r.Value1 and hasattr(r.Value1,'XAdvance') else 0)
                else:
                    c1,c2=s.ClassDef1.classDefs,s.ClassDef2.classDefs
                    for a in cov:
                        rec=s.Class1Record[c1.get(a,0)].Class2Record
                        for b in t.getGlyphOrder():
                            v=rec[c2.get(b,0)].Value1; x=getattr(v,'XAdvance',0) if v else 0
                            if x: out.setdefault((a,b),x)
    except Exception as e: print('kern',e)
    return out
def layout(txt,k='hb',size=1.,track=0.):
    """[(char, x, ops)] in units of size, baseline at 0; returns also the width"""
    t,gs,cm,hm,kn=font(k); x=0.; out=[]; prev=None
    for ch in txt:
        g=cm[ord(ch)]; 
        if prev: x+=kn.get((prev,g),0)/1000*size
        p=DecomposingRecordingPen(gs); gs[g].draw(p); out.append((ch,x,p.value)); x+=(hm[g][0]/1000+track)*size; prev=g
    return out,x-track*size
def cairo_text(c,txt,x,y,size,k='hb',track=0.,sx=1.):
    L,w=layout(txt,k,size,track)
    for ch,ox,ops in L:
        for op,a in ops:
            q=[(x+(ox+px/1000*size)*sx,y-py/1000*size) for px,py in a if px is not None] if a else []
            if op=='moveTo': c.move_to(*q[0])
            elif op=='lineTo': c.line_to(*q[0])
            elif op=='curveTo': c.curve_to(*q[0],*q[1],*q[2])
            elif op in('closePath','endPath'): c.close_path()
    c.fill(); return w*sx
def loops(ops,size=1.,step=.35):
    """closed polygons of one glyph, mm"""
    out=[];cur=None
    for op,a in ops:
        q=[np.array(p,float)/1000*size for p in a] if a else []
        if op=='moveTo': cur=[q[0]]
        elif op=='lineTo':
            n=max(1,int(np.linalg.norm(q[0]-cur[-1])/(step*3))); s=cur[-1]; cur+=[s+(q[0]-s)*i/n for i in range(1,n+1)]
        elif op=='curveTo':
            p0=cur[-1]; L=np.linalg.norm(q[0]-p0)+np.linalg.norm(q[1]-q[0])+np.linalg.norm(q[2]-q[1]); n=max(4,int(L/step)); u=np.linspace(0,1,n+1)[1:,None]; cur+=list((1-u)**3*p0+3*(1-u)**2*u*q[0]+3*(1-u)*u*u*q[1]+u**3*q[2])
        elif op in('closePath','endPath'):
            P=np.array(cur); 
            if np.linalg.norm(P[0]-P[-1])<1e-6: P=P[:-1]
            out.append(P)
    return out

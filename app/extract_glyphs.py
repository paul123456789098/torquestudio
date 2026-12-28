import json,string,os
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
def ext(path,chars):
    f=TTFont(path); gs=f.getGlyphSet(); cm=f.getBestCmap(); up=f['head'].unitsPerEm
    out={'u':up,'g':{}, 'cap':f['OS/2'].sCapHeight,'x':f['OS/2'].sxHeight}
    names={}
    for c in chars:
        if ord(c) not in cm: print('no',repr(c)); continue
        n=cm[ord(c)]; names[n]=c
        p=DecomposingRecordingPen(gs); gs[n].draw(p); s=[]
        for op,a in p.value:
            k={'moveTo':'M','lineTo':'L','qCurveTo':'Q','curveTo':'C','closePath':'Z','endPath':'Z'}[op]
            if k=='Q':
                pts=list(a)
                for i in range(len(pts)-1):
                    x,y=pts[i]
                    if i<len(pts)-2: ex,ey=(x+pts[i+1][0])/2,(y+pts[i+1][1])/2
                    else: ex,ey=pts[-1]
                    s+=['Q',x,y,ex,ey]
            else:
                s.append(k)
                for q in a: s+=[q[0],q[1]]
        out['g'][c]=[gs[n].width,' '.join((str(int(v)) if float(v).is_integer() else str(round(v,1))) if not isinstance(v,str) else v for v in s)]
    kern={}
    if 'GPOS' in f:
        for lk in f['GPOS'].table.LookupList.Lookup:
            for st in lk.SubTable:
                if st.LookupType==9: st=st.ExtSubTable
                if st.LookupType!=2: continue
                cov=st.Coverage.glyphs
                if st.Format==1:
                    for i,gl in enumerate(cov):
                        if gl not in names: continue
                        for pv in st.PairSet[i].PairValueRecord:
                            if pv.SecondGlyph in names and pv.Value1 and getattr(pv.Value1,'XAdvance',0): kern.setdefault(names[gl]+names[pv.SecondGlyph],pv.Value1.XAdvance)
                else:
                    cd1=st.ClassDef1.classDefs; cd2=st.ClassDef2.classDefs
                    for gl in cov:
                        if gl not in names: continue
                        c1=cd1.get(gl,0)
                        for g2,ch2 in names.items():
                            r=st.Class1Record[c1].Class2Record[cd2.get(g2,0)]
                            v=getattr(r.Value1,'XAdvance',0) if r.Value1 else 0
                            if v: kern.setdefault(names[gl]+ch2,v)
    out['k']=kern
    return out
chars=string.ascii_letters+string.digits+' .,’&+%-–?!/:€$#{}"[]()'
r={}
for key,p in {'c7':'barlow-condensed/files/barlow-condensed-latin-700-normal.woff2','c6':'barlow-condensed/files/barlow-condensed-latin-600-normal.woff2','s7':'barlow-semi-condensed/files/barlow-semi-condensed-latin-700-normal.woff2'}.items():
    r[key]=ext('node_modules/@fontsource/'+p,chars); print(key,r[key]['u'],r[key]['cap'],r[key]['x'],len(r[key]['g']),len(r[key]['k']))
json.dump(r,open('src/glyphs.json','w'),separators=(',',':'),ensure_ascii=False); print(os.path.getsize('src/glyphs.json'))

# outlines of the letters of the sign for a machine without font tools: writes glyphs.json
import os,json,math,sys
T=sys.argv[1]
def contours(ch,em):
    from fontTools.ttLib import TTFont
    from fontTools.pens.recordingPen import DecomposingRecordingPen
    f=contours.f=getattr(contours,'f',None) or TTFont(T); u=f['head'].unitsPerEm; gs=f.getGlyphSet(); g=f.getBestCmap()[ord(ch)]; p=DecomposingRecordingPen(gs); gs[g].draw(p); L=[]; cur=None
    for op,a in p.value:
        if op=='moveTo': cur=[a[0]]
        elif op=='lineTo': cur.append(a[0])
        elif op=='qCurveTo':
            pts=[cur[-1]]+list(a); q=[]
            for i in range(1,len(pts)-1): c=pts[i]; e=pts[i+1] if i==len(pts)-2 else ((pts[i][0]+pts[i+1][0])/2,(pts[i][1]+pts[i+1][1])/2); s0=cur[-1]; [cur.append(((1-t)**2*s0[0]+2*t*(1-t)*c[0]+t*t*e[0],(1-t)**2*s0[1]+2*t*(1-t)*c[1]+t*t*e[1])) for t in (.2,.4,.6,.8,1)]
        elif op=='curveTo':
            s0=cur[-1]; [cur.append(tuple((1-t)**3*s0[k]+3*t*(1-t)**2*a[0][k]+3*t*t*(1-t)*a[1][k]+t**3*a[2][k] for k in(0,1))) for t in (.17,.33,.5,.67,.83,1)]
        elif op in('closePath','endPath'):
            if len(cur)>1 and math.dist(cur[0],cur[-1])<1e-6: cur.pop()
            L.append([(x/u*em,y/u*em) for x,y in cur])
    return L,f['hmtx'][g][0]/u*em

D=json.load(open('/home/claude/film/sign.json')); json.dump({c:contours(c,1.0) for c in sorted(set(D['a']['txt']+D['b']['txt']))},open('/home/claude/film/glyphs.json','w'))

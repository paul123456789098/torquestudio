# where the bulbs sit in the letters of the light sign: along the middle of every stroke
import json,sys,numpy as np
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
from PIL import Image,ImageDraw,ImageFont
from scipy import ndimage as nd
F='/home/claude/work/blend/tex/fonts/kanit-700.ttf'
def line(txt,cap,step,space=0.0,PX=260):
    """cap: height of a capital in metres. returns glyph boxes and bulbs in metres, origin at the left end of the baseline"""
    f=TTFont(F); u=f['head'].unitsPerEm; ch=f['OS/2'].sCapHeight or 660; em=cap/ch*u; ft=ImageFont.truetype(F,int(round(em*PX))); x=0; B=[]; W=[]
    cm=f.getBestCmap(); hm=f['hmtx']
    from skimage.morphology import medial_axis
    for c in txt:
        adv=hm[cm[ord(c)]][0]/u*em
        if c!=' ':
            w=int(adv*PX)+80; h=int(em*PX*1.5); im=Image.new('L',(w,h)); ImageDraw.Draw(im).text((40,int(em*PX*1.1)),c,font=ft,fill=255,anchor='ls'); a=np.asarray(im)>127
            sk,d=medial_axis(a,return_distance=True); th=np.percentile(d[sk],70); ys,xs=np.nonzero(sk&(d>th*.62)); P=np.stack([xs,ys],1).astype(float); r=d[ys,xs]
            # greedy even spacing along the middle line: start at an end, always take the nearest free point at least one step away
            st=step*PX; left=np.ones(len(P),bool); lab,nl=nd.label(sk&(d>th*.62),np.ones((3,3))); 
            for l in range(1,nl+1):
                idx=np.nonzero(lab[ys,xs]==l)[0]
                if len(idx)<8: continue
                Q=P[idx]; nb=np.array([ (np.abs(Q-q).max(1)<=1).sum()-1 for q in Q]); e=np.nonzero(nb==1)[0]; s=e[0] if len(e) else 0
                # geodesic distance along the line from the start
                from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import dijkstra; from scipy.spatial import cKDTree
                pr=np.array(list(cKDTree(Q).query_pairs(1.5))); g=coo_matrix((np.linalg.norm(Q[pr[:,0]]-Q[pr[:,1]],axis=1),(pr[:,0],pr[:,1])),shape=(len(Q),)*2); D=dijkstra(g,directed=False,indices=s); D[~np.isfinite(D)]=1e9
                M=D[D<1e8].max(); n=max(1,round(M/st)); T=[]
                for k in range(n+1):
                    # all branches that are k steps away
                    c2=np.nonzero(np.abs(D-k*M/n)<.8)[0]
                    for i in c2:
                        if all(np.linalg.norm(Q[i]-t)>st*.72 for t in T): T.append(Q[i])
                for t in T: B.append((x+(t[0]-40)/PX,(int(em*PX*1.1)-t[1])/PX,c))
        x+=adv+space*em
    return dict(w=x-space*em,em=em,bulbs=B)
if __name__=='__main__':
    o={}
    for k,(t,c,s) in dict(a=('Light Up',1.18,.128),b=('Every Spin',1.18,.128)).items(): o[k]=dict(txt=t,**line(t,c,s)); print(t,'width',round(o[k]['w'],2),'em',round(o[k]['em'],3),'bulbs',len(o[k]['bulbs']))
    json.dump(o,open('/home/claude/film/sign.json','w'))
    W=1500; im=Image.new('RGB',(W,520),(20,20,24)); d=ImageDraw.Draw(im); s=W/9.4
    for j,k in enumerate('ab'):
        ft=ImageFont.truetype(F,int(o[k]['em']*s)); y=230+j*240; d.text((10,y),o[k]['txt'],font=ft,fill=(90,80,60),anchor='ls')
        for bx,by,_ in o[k]['bulbs']: d.ellipse((10+bx*s-5,y-by*s-5,10+bx*s+5,y-by*s+5),fill=(255,220,150))
    im.save('/tmp/bulbs.png')

# headings fused into the glaze: signed distance fields, 8 bit, +-1.4 cm
import numpy as np,json,sys
from PIL import Image,ImageDraw,ImageFont
from scipy.ndimage import distance_transform_edt as edt
RANGE=1.4
def line_metrics(txt,wght,track):
    f=ImageFont.truetype(f'fonts/albert-{wght}.ttf',1000); x=0; pos=[]
    for i,c in enumerate(txt):
        pos.append(x); adv=f.getlength(txt[i:i+2])-f.getlength(txt[i+1:i+2]) if i+1<len(txt) else f.getlength(c); x+=adv+track*1000
    b=f.getbbox('H',anchor='ls'); return f,pos,-b[1]
def make(name,lines,ppc=13.0,ss=3,pad=2.0):
    """lines: dict(t,x,base,cap | fit, w) in cm; y down from the block top"""
    items=[]
    X1=Y1=0
    for L in lines:
        w=L.get('wght',900); tr=L.get('track',-.022); f,pos,cap=line_metrics(L['t'],w,tr)
        bb=[ (p+f.getbbox(c,anchor='ls')[0],p+f.getbbox(c,anchor='ls')[2]) for p,c in zip(pos,L['t']) if c!=' ']
        l=min(b[0] for b in bb); r=max(b[1] for b in bb)
        if 'fit' in L: s=L['fit']/(r-l)
        else: s=L['cap']/cap
        x0=L.get('x',0)-l*s
        if L.get('al')=='c': x0=L.get('x',0)-(l+r)/2*s
        if L.get('al')=='r': x0=L.get('x',0)-r*s
        L['cap']=cap*s; L['w']=(r-l)*s; items.append((L,w,pos,s,x0)); 
    y=0
    for L,w,pos,s,x0 in items:
        if 'base' not in L: y+=L.get('gap',0)+L['cap']; L['base']=y
        else: y=L['base']
        desc=.30*L['cap'] if any(c in 'gjpyqQ,;' for c in L['t']) else .03*L['cap']
        X1=max(X1,x0+pos[-1]*s+1.2*L['cap'] if False else L.get('x',0)+(L['w'] if L.get('al') is None else (L['w']/2 if L.get('al')=='c' else 0))); Y1=max(Y1,L['base']+desc)
    top=min(L['base']-L['cap']*(1.32 if any(c in 'åÅØøæ' for c in L['t']) else 1.05) for L,*_ in items); left=min(L.get('x',0)-(0 if L.get('al') is None else (L['w']/2 if L.get('al')=='c' else L['w'])) for L,*_ in items)
    W=X1-left+2*pad; H=Y1-top+2*pad; pw=int(np.ceil(W*ppc/4)*4); ph=int(np.ceil(H*ppc/4)*4)
    im=Image.new('L',(pw*ss,ph*ss),0); d=ImageDraw.Draw(im); k=ppc*ss
    for L,w,pos,s,x0 in items:
        f=ImageFont.truetype(f'fonts/albert-{w}.ttf',s*1000*k)
        for p,c in zip(pos,L['t']): d.text(((x0+p*s-left+pad)*k,(L['base']-top+pad)*k),c,font=f,fill=255,anchor='ls')
    a=np.array(im)>127; sd=(edt(a)-edt(~a))/k
    sd=sd.reshape(ph,ss,pw,ss).mean((1,3)); v=np.clip(.5+sd/(2*RANGE),0,1); Image.fromarray((v*255+.5).astype(np.uint8)).save(f'gen/sdf_{name}.png')
    return dict(w=pw/ppc,h=ph/ppc,ox=left-pad,oy=top-pad,pw=pw,ph=ph,lines=[dict(t=L['t'],cap=round(L['cap'],3),base=round(L['base'],3),w=round(L['w'],3)) for L,*_ in items])
if __name__=='__main__':
    from headings import H
    out={k:make(k,**v) if isinstance(v,dict) else make(k,v) for k,v in H.items()}; json.dump(out,open('gen/sdf.json','w'),ensure_ascii=False,indent=0)
    for k,v in out.items(): print(k,v['pw'],v['ph'],round(v['w'],1),round(v['h'],1),[ (l['t'],l['cap'],l['w']) for l in v['lines']])

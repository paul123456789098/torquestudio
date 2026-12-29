# the light of every reel, wide and upright: what the shadows get, frame by frame
ss=lambda t:(lambda q:q*q*(3-2*q))(max(0.,min(1.,t)))
F=dict(s=1.35,con=1.23)
import os,numpy as np
_J={}
import json,cv2
def _m(n,f):
    """where the jar is: matrix of frame f, halves between neighbours"""
    up=n.startswith('p_'); b=n[-1]; k='num'+n
    if k not in _J: d=json.load(open('/home/claude/work/src2/%s_%s.json'%('p' if up else 'm','l' if b=='l' else 's'))); _J[k]={i:np.array(q['m'],float) for i,q in (enumerate(d['f']) if 'f' in d else ((int(a),b) for a,b in d.items()))}
    F_=_J[k]; i=int(f); return F_[i] if f==i or i+1 not in F_ else (F_[i]*(1-(f-i))+F_[i+1]*(f-i))
def _box(m,ar):
    p=lambda z:(lambda w:((m[2]*z+m[3])/w,(m[6]*z+m[7])/w))(m[14]*z+m[15]); (x0,y0),(x1,y1)=p(0.),p(.95); return ((x0+x1)/4+.5),(.5-(y0+y1)/4),abs(y1-y0)
def jar(n,f):
    """outline of the jar in frame f: taken from the nearest outline that was shot and moved with the jar"""
    p='/home/claude/work/film/mj_'+n+'.npz'
    if n not in _J: _J[n]=(lambda z:(z['a'],[float(x) for x in z['n']]))(np.load(p)) if os.path.exists(p) else None
    if _J[n] is None: return None
    A,K=_J[n]; i=min(range(len(K)),key=lambda i:abs(K[i]-f)); h,w=A[i].shape
    if abs(K[i]-f)<.01: return A[i]
    a,b=_box(_m(n,K[i]),w/h),_box(_m(n,f),w/h); s=b[2]/a[2]; M=np.float32([[s,0,b[0]*w-a[0]*w*s],[0,s,b[1]*h-a[1]*h*s]]); return cv2.warpAffine(A[i],M,(w,h),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
# how bright the label of the hero jar was shot, by frame; it is brought to one level so that the product never sinks into the dark
LAB={k:{float(f):v for f,v in d.items()} for k,d in __import__('json').load(open('/home/claude/work/film/lab.json')).items()}
for k in ('s','p_s'): LAB[k][6.]=.4352
for k in ('l','p_l'): LAB[k][46.]=.5305
def own(n,f,to=.57): K=sorted(LAB[n]); return max(0.,min(2.,float(np.log2(to/np.interp(f,K,[LAB[n][k] for k in K])))))
def tag(n,f,w,h):
    """the price tag of frame f as a soft patch: when the light of the shelf goes out the tag goes out with it, nothing is left hanging in the air"""
    k='num'+n; _m(n,f) if k not in _J else 0; key='tag'+n
    if key not in _J: d=json.load(open('/home/claude/work/src2/%s_s.json'%('p' if n.startswith('p_') else 'm'))); _J[key]={int(a):np.array(b['g'],float) for a,b in d.items()}
    g=_J[key][int(f)]; P=[]
    for x,z in ((-.62,-.30),(.60,-.30),(.60,.24),(-.62,.24)):
        q=[g[r*4]*x+g[r*4+1]*-.0156+g[r*4+2]*z+g[r*4+3] for r in (0,1,3)]; P.append(((q[0]/q[2]*.5+.5)*w,(.5-q[1]/q[2]*.5)*h))
    m=np.zeros((h,w),np.float32); cv2.fillPoly(m,[np.round(np.array(P)*8).astype(np.int32)],1.,cv2.LINE_AA,3); return cv2.GaussianBlur(m,(0,0),w*(.022 if h>w else .010))
def alone(n,f,w,h):
    """the jar without anything that stands below it, a little wider than it is"""
    j=jar(n,f); H,W=j.shape; m=_m(n,f); q=[m[r*4+1]*-.42+m[r*4+3] for r in (1,3)]; y=int((.5-q[0]/q[1]*.5+.022)*H); a=j.astype(np.float32)/255; a[y:]=0; k=max(3,W//130)|1; a=cv2.GaussianBlur(cv2.dilate(a,np.ones((k,k),np.uint8)),(0,0),W/260); a[min(H,y+W//130+2):]=0; return cv2.resize(a,(w,h),interpolation=cv2.INTER_LINEAR)
def lampu(n,f):
    """the lamp over the jar in the evening scene: where it stands in frame f"""
    key='lu'+n
    if key not in _J: _J[key]=json.load(open('/home/claude/work/src2/%s_u.json'%('p' if n.startswith('p_') else 'm')))
    d=_J[key]; m=np.array(d['f'][int(f)]['m'],float); X,Y,Z=d['jar']; q=[m[r*4]*X+m[r*4+1]*Y+m[r*4+2]*(Z+.62)+m[r*4+3] for r in (0,1,3)]; t=[m[r*4]*X+m[r*4+1]*Y+m[r*4+2]*(Z+1.62)+m[r*4+3] for r in (0,1,3)]
    return q[0]/q[2]*.5+.5,.5-q[1]/q[2]*.5,abs(t[1]/t[2]-q[1]/q[2])*.5
def look(n,f,up=''):
    """n: reel, f: number of the raw frame"""
    o=dict(T=.29,k=.53,hi=2.8,lo=.25,haze=.62); vd=0.
    if n=='h': pass
    elif n=='s': vd=ss((f-34)/11.)
    elif n=='l': vd=1-ss((f-20)/11.)
    elif n=='u': e=ss((f-42)/6.); o.update(T=.20+.12*e,k=.50+.10*e,hi=3.0+.7*e,lo=0.,haze=.30+.08*e)
    elif n in 'pc': o.update(T=.27,haze=.60)
    elif n=='f': o.update(haze=1.25,T=.37,k=.57)
    elif n=='z': o=dict(flat=True,lo=.85,haze=.9)
    elif n=='v': return dict(ev=.35+own(up+'v',f))
    if vd: o['haze']=.62*(1-vd)
    r=dict(F,open=o,void=vd)
    if n=='u': lampu(up+n,min(f,44)); d=_J['lu'+up+n]; m=np.array(d['f'][int(f)]['m'],float); X,Y,Z=d['jar']; q=lambda x,z:(lambda a:(a[0]/a[2]*.5+.5,.5-a[1]/a[2]*.5))([m[r*4]*(X+x)+m[r*4+1]*Y+m[r*4+2]*(Z+z)+m[r*4+3] for r in (0,1,3)]); r['calm']=(.735 if up else .795,q(-.50,.5)[0],q(.50,.5)[0],q(0,1.0)[1])
    if n=='u' and f>44: x,y,u=lampu(up+n,f); r['spot']=(x,y,u*1.30,3.6*ss((f-44.5)/3.5))
    j=jar(up+n,f) if n in 'hsl' else None
    if n=='s' and f>36: r['tag']=(up+n,f,ss((f-36.5)/6.5),ss((f-41.)/8.))
    if j is not None:
        if n=='l': j=(j.astype(np.float32)*(1-ss((f-30)/10.))).astype(np.uint8)
        r['jar']=j; o['own']=own(up+('s' if n in 'hs' else 'l'),f)
    return r

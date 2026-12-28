import numpy as np, json
from scipy.optimize import least_squares
C=np.load('/tmp/cont.npy',allow_pickle=True)
def bz(P,t): t=t[:,None]; return (1-t)**3*P[0]+3*(1-t)**2*t*P[1]+3*(1-t)*t*t*P[2]+t**3*P[3]
def seg(c,a,b):
    # contour points between two anchors, going the short way that matches order
    i=np.argmin(((c-a)**2).sum(1)); j=np.argmin(((c-b)**2).sum(1)); n=len(c)
    f=[c[k%n] for k in range(i,i+((j-i)%n)+1)]; g=[c[k%n] for k in range(i,i-((i-j)%n)-1,-1)]
    return np.array(f if len(f)<=len(g) else g)
def fit(c,a,b,t0,t1):
    a,b=np.array(a,float),np.array(b,float); q=seg(c,a,b); T=np.linspace(0,1,60); L=np.hypot(*(b-a))
    def P(x):
        k=0
        if t0 is None: p1=a+x[0:2]; k=2
        else: p1=a+np.array(t0)/np.hypot(*t0)*abs(x[0]); k=1
        if t1 is None: p2=b+x[k:k+2]
        else: p2=b-np.array(t1)/np.hypot(*t1)*abs(x[k])
        return np.array([a,p1,p2,b])
    def res(x):
        p=bz(P(x),T); d=np.sqrt(((q[:,None]-p[None])**2).sum(2)).min(1); return np.r_[d,(np.abs(x)/L*.002)]
    x0=[]; d=(b-a)/3
    x0+= list(d) if t0 is None else [L*.4]
    x0+= list(-d) if t1 is None else [L*.4]
    s=least_squares(res,x0); return P(s.x),np.abs(res(s.x)[:len(q)]).max()
def path(c,A):
    """A: list of (x,y,kind,t0,t1): kind of the segment that leaves the anchor"""
    out=[]; worst=0
    for i,(x,y,k,t0,t1) in enumerate(A):
        n=A[(i+1)%len(A)]
        if k=='L': out.append(['L',n[0],n[1]])
        else:
            P,e=fit(c,(x,y),n[:2],t0,t1); worst=max(worst,e); out.append(['C',*P[1],*P[2],*P[3]])
    return [['M',A[0][0],A[0][1]]]+out,worst
R,D,Lf,U=(1,0),(0,1),(-1,0),(0,-1)
def pglyph(c,d):
    return [(75.85+d,21.7,'L',0,0),(91.2+d,21.7,'C',R,D),(95.5+d,25.9,'C',None,R),(109.7+d,20.75,'C',R,D),(130.0+d,44.9,'C',D,Lf),(108.2+d,69.05,'C',Lf,None),(96.8+d,65.45,'L',0,0),(96.8+d,89.2,'L',0,0),(81+d,89.2,'L',0,0),(81+d,35.05,'L',0,0),(75.85+d,35.05,'L',0,0)]
res={}
res['p1'],e=path(C[2],pglyph(0,0)); print('p1',e)
l=[(182.5,2.72,'L',0,0),(201.8,2.72,'C',R,D),(205.65,6.6,'L',0,0),(205.65,63.5,'C',D,None),(208.2,72.9,'C',None,None),(203.2,87.35,'C',None,U),(187.75,60.0,'L',0,0),(187.75,15.75,'L',0,0),(182.5,15.75,'L',0,0)]
res['l'],e=path(C[6],l); print('l',e)
dn=(236.45-228.6,49.6-27.2); up=(242.4-236.45,27.2-49.6); sl=(242.8-254.6,71.4-40.2); sl2=(216.2-225.2,39.6-59.0)
y=[(211.0,21.5,'L',0,0),(222.4,21.5,'C',R,dn),(228.6,27.2,'L',0,0),(236.45,49.6,'L',0,0),(242.4,27.2,'C',up,R),(248.3,21.5,'L',0,0),(260.05,21.5,'L',0,0),(260.05,34.95,'C',None,sl),(254.6,40.2,'L',0,0),(242.8,71.4,'C',sl,Lf),(218.0,90.5,'L',0,0),(214.2,90.5,'C',Lf,U),(206.5,82.8,'C',U,R),(214.2,75.15,'L',0,0),(217.3,75.15,'C',R,U),(226.55,65.0,'C',U,sl2),(224.4,57.3,'L',0,0),(215.4,37.8,'C',sl2,None),(211.0,34.8,'L',0,0)]
res['y'],e=path(C[7],y); print('y',e)
json.dump(res,open('paths.json','w'))

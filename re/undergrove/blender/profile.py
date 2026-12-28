# profile of a 355 ml sleek 204.5/202 can, mm, y=0 table, y=155.73 top of the seam
import numpy as np, json
def bez(p,n): 
    t=np.linspace(0,1,n)[:,None]; p=np.array(p,float); return (1-t)**3*p[0]+3*(1-t)**2*t*p[1]+3*(1-t)*t**2*p[2]+t**3*p[3]
def arc(cx,cy,r,a0,a1,n): a=np.radians(np.linspace(a0,a1,n)); return np.stack([cx+r*np.cos(a),cy+r*np.sin(a)],1)
def join(*s):
    o=[s[0]]
    for q in s[1:]: o.append(q[1:] if np.linalg.norm(q[0]-o[-1][-1])<1e-3 else q)
    return np.concatenate(o)
H=155.73; R=28.70
line=lambda a,b,n: np.linspace(a,b,n)
# outside, from the dome centre out to the stand and up the wall to the neck
dome=[]; rd=np.linspace(0,20.6,40); Rs=46.0; top=10.6; ydome=top-(Rs-np.sqrt(Rs**2-rd**2)); dome=np.stack([rd,ydome],1)
ye=ydome[-1]
under=join(dome,bez([(20.6,ye),(21.9,ye-.75),(22.25,ye-1.7),(22.35,ye-2.9)],14),line((22.35,ye-2.9),(22.65,1.35),8),bez([(22.65,1.35),(22.75,.35),(23.2,0),(23.75,0)],10),bez([(23.75,0),(24.5,0),(24.95,.55),(25.45,1.35)],12))
heel=bez([(25.45,1.35),(26.95,3.75),(28.7,6.2),(28.7,11.8)],34)
wall=line((28.7,11.8),(28.7,142.2),90)
neck=join(bez([(28.7,142.2),(28.7,145.6),(26.42,146.6),(26.38,150.3)],40),line((26.38,150.3),(26.38,153.15),5))
outer=join(under,heel,wall,neck)
# seam: closed section
seam=join(line((26.38,153.15),(26.62,153.12),3),bez([(26.62,153.12),(27.2,153.05),(27.42,153.2),(27.45,153.6)],8),line((27.45,153.6),(27.40,155.0),8),bez([(27.40,155.0),(27.38,155.52),(27.12,155.73),(26.82,155.73)],9),bez([(26.82,155.73),(26.5,155.73),(26.28,155.5),(26.24,155.1)],8))
ring=join(line((26.24,155.1),(25.75,152.8),6),bez([(25.75,152.8),(25.4,151.6),(24.75,150.6),(24.55,149.75)],10),bez([(24.55,149.75),(24.4,148.95),(23.55,148.95),(23.42,149.7)],14),bez([(23.42,149.7),(23.3,150.6),(23.25,151.0),(23.0,151.3)],8),bez([(23.0,151.3),(22.9,151.45),(22.8,151.5),(22.7,151.5)],5))
prof=dict(H=H,R=R,panelY=151.5,outer=outer.round(4).tolist(),seam=seam.round(4).tolist(),ring=ring.round(4).tolist(),under=len(under),t=.12)
json.dump(prof,open('/home/claude/work/geo/can_profile.json','w')); 
if __name__=='__main__':
    # inner volume check up to the panel
    o=outer; m=(o[:,0]>22.6)|(np.arange(len(o))>=len(under)); wallp=o[len(under)-1:]; y=np.linspace(1.4,151.5,3000); r=np.interp(y,wallp[:,1],wallp[:,0])-.12; V=np.trapezoid(np.pi*r**2,y); d=under[:40]; Vd=np.trapezoid(2*np.pi*d[:,0]*d[:,1],d[:,0]); print('gross ml',V/1000,'dome ml',Vd/1000,'net',(V-Vd)/1000)

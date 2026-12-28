# Strata 01: every curve the shoe is built from. Units: mm. x heel->toe, y lateral(-) -> medial(+), z up. Right shoe, EU 43.
import numpy as np
from scipy.interpolate import PchipInterpolator, CubicSpline, splprep, splev
L=305.0
IN0,INL=16.0,275.0            # start and length of the inside of the shoe (EU 43): the 12% and 75% points are measured on it
X12=IN0+.12*INL; X75=IN0+.75*INL
def pch(p): p=np.array(p,float); f=PchipInterpolator(p[:,0],p[:,1],extrapolate=True); return f
def cub(p):
    p=np.array(p,float); return CubicSpline(p[:,0],p[:,1],bc_type='natural')
# plan outline of the midsole (widest point of the side wall), closed loop, starts at the heel, medial side first
_med=[(0,0),(1.0,10.5),(5.2,19.6),(13.2,29.3),(23,35.8),(35,39.8),(50,42.0),(68,42.4),(84,41.0),(102,38.8),(120,38.2),(138,41.0),(156,46.8),(174,52.8),(192,57.2),(209,59.4),(227,59.2),(245,56.0),(263,48.8),(279,38.6),(291,26.4),(299,13.4),(303.8,1.0)]
_lat=[(305,-6.0),(303.4,-16.0),(297.4,-25.6),(285,-36.6),(270,-45.6),(252,-52.0),(233,-55.6),(217,-56.6),(202,-55.2),(187,-51.4),(173,-46.6),(157,-42.0),(138,-39.4),(114,-39.4),(96,-41.6),(77,-44.6),(62,-45.6),(47,-44.4),(32,-39.0),(19.4,-30.2),(8.6,-19.2),(1.6,-8.0)]
_o=np.array(_med+_lat+[_med[0]],float)
_tck,_=splprep(_o.T,s=6.0,per=True)
def outline(n=2400):
    p=np.array(splev(np.linspace(0,1,n,endpoint=False),_tck)).T; return p
# side silhouettes
TOP=cub([(-2,59.6),(14,60.0),(30,58.8),(55,57.0),(80,56.4),(100,57.6),(117,58.4),(132,57.0),(146,53.4),(163,48.6),(181,44.6),(200,42.0),(215,41.6),(232,42.6),(250,45.6),(267,50.0),(283,55.0),(297,59.6),(306,62.6)])
BOT=pch([(-2,44),(0,40.0),(4,31.0),(10,22.0),(18,13.6),(28,6.8),(38,3.0),(49,1.0),(62,.2),(78,0),(98,.5),(118,2.4),(136,3.2),(154,2.0),(174,.2),(196,0),(210,.7),(224,2.4),(238,5.6),(252,10.6),(266,17.6),(280,27.0),(291,37.0),(299,47.0),(305,57.0),(307,61)])
# top of the foot bed (insole included) and the sheet of carbon, on the centre line
def FOOT(x):
    x=np.asarray(x,float); b=BOT(np.clip(x,30,270)); t=np.interp(x,[0,X12,X75,300],[40.6,39.0,31.0,27.0])
    s=PchipInterpolator([0,20,X12,90,130,170,X75,250,275,300],[43.0,41.2,39.0+BOT(X12),36.9,35.0,33.0,31.0+BOT(X75),33.6+3.0,33.0+10.6,34.0+19.6])
    return s(x)
# stack on the centre line, from the road up: rubber 2.0, lower foam, plate .9, upper foam, insole 3.0
RUB=2.0; PLT=.9; INS=3.0
def PLATE(x):   # middle of the sheet
    s=PchipInterpolator([10,22,X12,80,105,130,155,180,200,X75,240,256,270,284],[29.6,29.0,2.0+25.1+.45+BOT(X12),27.6,26.6,24.0,20.0,16.0,13.9,2.0+10.6+.45+BOT(X75),17.0,22.6,28.8,36.0])
    return s(x)
# plan of the sheet
_pm=[(16,0),(17.4,9),(22,17.4),(31,23.8),(45,26.6),(62,26.2),(82,23.6),(104,21.2),(124,21.4),(146,25.4),(168,32.2),(190,38.4),(208,41.2),(226,40.6),(243,36.4),(258,28.8),(269,18.6),(275,8)]
_pl=[(277,-2.5),(274,-12.6),(265,-22.8),(252,-31.4),(236,-37.4),(219,-39.4),(202,-37.4),(184,-32.4),(164,-26.8),(143,-23.0),(122,-21.8),(101,-22.6),(80,-25.2),(60,-27.4),(44,-26.8),(30,-22.8),(21.4,-15.8),(17,-8)]
def plate_outline(n=1600):
    o=np.array(_pm+_pl+[_pm[0]],float); t,_=splprep(o.T,s=4.0,per=True); return np.array(splev(np.linspace(0,1,n,endpoint=False),t)).T
if __name__=='__main__':
    o=outline(); print('len',o[:,0].min(),o[:,0].max(),'fore',np.ptp(o[(o[:,0]>200)&(o[:,0]<230),1]),'waist',[np.ptp(o[abs(o[:,0]-x)<1,1]) for x in (68,114,215)])
    for x in (X12,X75): print('x',x,'foot',FOOT(x)-BOT(x),'plate',PLATE(x)-BOT(x))
    p=plate_outline(); a=.5*abs(np.sum(p[:,0]*np.roll(p[:,1],-1)-p[:,1]*np.roll(p[:,0],-1))); print('plate area',a,'mass g',a*PLT*1.55e-3)

# neutral detail of the scans for the things in the rooms: brightness against the average, a mean of 1 lies at the middle of the scale
import numpy as np, cv2, sys
S='/home/claude/og/film/scans/'; O='/home/claude/og/film/scans3/'
def rd(f): return cv2.imread(S+f+'.jpg').astype(np.float32)/255
def sq(a,n=2048): return cv2.resize(a,(n,n),interpolation=cv2.INTER_AREA)
def save(n,a,lo=40.):
    a=a/a.mean(); q=cv2.GaussianBlur(a,(0,0),lo*8) if lo else 1.; a=a/q*1. if lo else a; a/=a.mean(); cv2.imwrite(O+n+'_d.jpg',np.clip(a*127.5+.5,0,255).astype(np.uint8),[1,93]); print(n,'std %.3f'%a.std())
g=lambda a,w=(.3,.4,.3): (a**2.2)@np.array(w[::-1],np.float32)
two=lambda n,w,k: sq(g(rd(n+'_diff'),w))*(1-k+k*sq(rd(n+'_ao'))[...,1])
save('linen',two('rough_linen',(.3,.4,.3),.6))
save('terry',two('terry_cloth',(0,.5,.5),.7))
save('velvet',two('velour_velvet',(.6,.2,.2),.5))
save('leather',two('leather_white',(.3,.4,.3),.6))
save('clay',sq(g(rd('clay_plaster_diff_2k'))),0)
save('plaster',sq(g(rd('painted_plaster_wall_diff'))),0)
for n,f in (('oak','oak_veneer_01_diff'),('walnut','walnut_veneer_diff_2k')): a=sq(rd(f)); cv2.imwrite(O+n+'_c.jpg',(a*255).astype(np.uint8),[1,93]); print(n,(a.reshape(-1,3)**2.2).mean(0)[::-1].round(3))

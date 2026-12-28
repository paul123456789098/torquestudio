from parts import *
def cal(h):
    C=22.; A0=np.radians(118)                              # sits behind the axle, a little above
    def f(x,yy,zz,r,a):
        b=(a-A0+np.pi)%TAU-np.pi; u=b*150; ax=abs(x-C); xx=np.full(r.shape,ax,F)
        taper=np.clip((r-110)/90,0,1)
        d=rbox2(np.abs(u)-(97+10*taper),np.maximum(xx-47,np.abs(r-150)-46),11)
        d=smax(d,(np.abs(u)*.55+r)-228,9)                   # shoulders fall towards the ends
        # slot for the disc and the pads
        d=smax(d,-np.maximum(xx-19.5,r-173.5),2.0)
        # pad windows through the bridge
        for s in(-1,1):
            w=rbox2(np.abs(u-s*37)-24,np.full(r.shape,ax-15.5,F),6); d=smax(d,-np.maximum(w,168-r),3)
        # piston bosses, three a side, with recessed caps
        for uc in(-58,0,58):
            q=np.hypot(u-uc,r-139); rad=22.5 if uc else 24.5
            d=smin(d,np.maximum(q-rad,xx-52.5)-1.0,6)
            d=smax(d,-np.maximum(q-(rad-5.2),50.6-xx),1.0)
            cap=np.maximum(q-(rad-6.4),xx-52.6)-.5; cap=np.maximum(cap,-np.maximum(np.hypot(np.abs(u-uc)-7.5,r-139)-2.0,50.8-xx)); d=np.minimum(d,cap)
        # milled lightening pockets along the top of the bridge and between the bosses
        for uc in(-29,29):
            w=rbox2(np.abs(u-uc)-4.6,np.abs(r-164)-11,4); d=smax(d,-np.maximum(w,43.5-xx),2.0)
        w=rbox2(np.abs(u)-70,np.abs(r-183)-3.4,3); d=smax(d,-np.maximum(w,42.8-xx),1.6)
        # bridge bolts
        for uc in(-88,88):
            q=np.hypot(u-uc,r-158); d=smin(d,np.maximum(q-10.5,xx-46)-1,3); d=smax(d,-np.maximum(q-7.6,46.0-xx),.6)
            hd=np.maximum(q-6.4,xx-51)-.6; c=np.arctan2(r-158,u-uc); hx=q*np.cos(((c+np.pi/6)%(np.pi/3))-np.pi/6)-3.4; hd=np.maximum(hd,-np.maximum(hx,47-xx)); d=np.minimum(d,hd)
        return d
    # tight box around the rotated body
    return slices((C-56,-20,-172),(C+56,206,96),h,f)
if __name__=='__main__':
    h=float(sys.argv[1]); fld,o=cal(h); v,f,n,c=polygonise(fld,o,h); np.savez(f'caliper_{h}.npz',v=v,f=f,n=n,c=c); print(v.min(0),v.max(0))

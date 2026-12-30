# smooth fair-faced concrete: a joint, a tie hole, a breath of tone. nothing speckled anywhere
import numpy as np, cv2, math, sys, time, json, os
sys.path.insert(0,'/home/claude/og/film/tex'); from conc import noise, rs
O='/home/claude/og/film/tex/out2/'; os.makedirs(O,exist_ok=True)
BASE=(.575,.560,.532)
def lines(n,p,w): x=np.arange(n)+.5; return np.exp(-((x-p)/w)**2)
def wall(W,H,ppm,seed,pw=1.8,ph=.9,lift=3,tone=.012,joint=.34,ties=True,base=BASE,cloud=1.):
    """W x H metres of panels. albedo, height in mm, roughness; row 0 is the top"""
    r=rs(seed); w,h=int(round(W*ppm)),int(round(H*ppm)); L=np.ones((h,w),np.float32); hei=.35*noise(h,w,ppm*1.1,ppm*1.3,seed+72,2).astype(np.float32)
    cols,rows=int(math.ceil(W/pw)),int(math.ceil(H/ph)); lt=r.normal(0,tone*.8,rows//lift+2)
    for j in range(rows):
        y1=h-int(round(j*ph*ppm)); y0=max(0,h-int(round((j+1)*ph*ppm)))
        for i in range(cols):
            x0,x1=int(round(i*pw*ppm)),min(w,int(round((i+1)*pw*ppm)))
            if x1>x0 and y1>y0: L[y0:y1,x0:x1]*=1+r.normal(0,tone)+lt[j//lift]; hei[y0:y1,x0:x1]+=r.normal(0,.16)
    L*=1+cloud*(.010*noise(h,w,ppm*2.4,ppm*1.9,seed+11,2)+.005*noise(h,w,ppm*.8,ppm*.7,seed+12,1))
    lw=max(.85,.0032*ppm); v=np.zeros(w,np.float32); u=np.zeros(h,np.float32)
    for i in range(1,cols): v=np.maximum(v,lines(w,i*pw*ppm,lw))
    for j in range(1,rows): u=np.maximum(u,lines(h,h-j*ph*ppm,lw))
    J=np.maximum(v[None],u[:,None]); L*=1-joint*J; hei-=1.3*J
    if ties:
        R=.0145*ppm; pad=int(R*3)+3
        for j in range(rows):
            for i in range(cols):
                for a in (.1667,.5,.8333):
                    for b in (.25,.75):
                        cx,cy=(i+a)*pw*ppm,h-(j+b)*ph*ppm; y0,y1,x0,x1=max(0,int(cy)-pad),min(h,int(cy)+pad+1),max(0,int(cx)-pad),min(w,int(cx)+pad+1)
                        if y1<=y0 or x1<=x0: continue
                        y,x=np.mgrid[y0:y1,x0:x1].astype(np.float32); d=np.hypot(x+.5-cx,y+.5-cy)/R; k=np.clip((1.18-d)/.36,0,1); k=k*k*(3-2*k); L[y0:y1,x0:x1]*=1-.42*k; hei[y0:y1,x0:x1]-=9*k
    return L[...,None]*np.array(base,np.float32),hei,np.full((h,w),.60,np.float32)
def slab(W,H,ppm,seed,joint=4.6,base=(.52,.507,.482),cloud=1.):
    r=rs(seed); w,h=int(round(W*ppm)),int(round(H*ppm)); L=1+cloud*(.016*noise(h,w,ppm*3.4,ppm*2.8,seed+3,2)+.007*noise(h,w,ppm*.9,ppm*.9,seed+4,1)); hei=np.zeros((h,w),np.float32)
    if joint:
        lw=max(.9,.0030*ppm); v=np.zeros(w,np.float32); u=np.zeros(h,np.float32); k=joint*.5
        while k<W: v=np.maximum(v,lines(w,k*ppm,lw)); k+=joint
        k=joint*.5
        while k<H: u=np.maximum(u,lines(h,k*ppm,lw)); k+=joint
        J=np.maximum(v[None],u[:,None]); L=L*(1-.42*J); hei-=3*J
    return (L[...,None]*np.array(base,np.float32)).astype(np.float32),hei,np.full((h,w),.42,np.float32)
def save(n,a,hei,ro,water=None,scale=12.):
    s=np.where(a<=.0031308,a*12.92,1.055*np.clip(a,0,1)**(1/2.4)-.055); cv2.imwrite(O+n+'_a.png',(np.clip(s,0,1)[...,::-1]*65535+.5).astype(np.uint16),[16,1]); cv2.imwrite(O+n+'_h.png',(np.clip(hei/scale*.5+.5,0,1)*65535).astype(np.uint16),[16,1])
    m=[float(v) for v in cv2.mean(a)[:3]]; J=json.load(open(O+'means.json')) if os.path.exists(O+'means.json') else {}; J[n]=m; J[n+'_r']=float(ro.mean()); json.dump(J,open(O+'means.json','w'))
def go(n,f):
    if len(sys.argv)>1 and n not in sys.argv[1:]: return
    t=time.time(); q=f(); save(n,*q); print(n,q[0].shape,'%.0fs'%(time.time()-t),'mean %.3f std %.4f'%(q[0].mean(),(q[0][...,1]/q[0][...,1].mean()).std()),flush=True)
if __name__=='__main__':
    go('lw_tall',lambda: wall(30,17.4,270,21)); go('bw',lambda: wall(46,17.4,215,22,pw=2.0,ph=2.9,lift=9)); go('fin',lambda: wall(8,17.4,220,23,pw=1.0,ph=2.9,lift=9)); go('ceil',lambda: wall(27.7,46,170,24,pw=2.4,ph=1.2,ties=False)); go('g8',lambda: wall(8,8,300,25,ties=False,joint=0,tone=0.)); go('floor',lambda: slab(30,76,130,26,joint=6.))
    go('sl',lambda: wall(46,19,255,31)); go('rib',lambda: wall(26,1.8,330,32,pw=2.6,ph=1.8,lift=9)); go('sf',lambda: slab(12,24,220,33,joint=6.)); go('sfw',lambda: slab(20,20,200,34,joint=0)); go('fa',lambda: wall(72,31,150,41,pw=2.4,ph=1.2)); go('bk',lambda: wall(32,12.6,270,42)); go('cf',lambda: slab(82,64,90,43,joint=7.)); go('lg',lambda: wall(5.2,2.4,620,44,pw=9,ph=9,ties=False,joint=0,tone=0.,cloud=.8))

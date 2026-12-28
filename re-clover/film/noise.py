import numpy as np, numba as nb, math
@nb.njit(cache=True)
def h3(i,j,k,s):
    n=(i*374761393+j*668265263+k*2147483647+s*1274126177)&0xffffffff; n=((n^(n>>13))*1274126177)&0xffffffff; n=((n^(n>>15))*2246822519)&0xffffffff; return (n^(n>>16))&0xffffffff
@nb.njit(cache=True)
def g2(h,x,y):
    a=(h&1023)*(math.pi*2/1024); return math.cos(a)*x+math.sin(a)*y
@nb.njit(cache=True)
def perlin(x,y,s):
    i=math.floor(x);j=math.floor(y);fx=x-i;fy=y-j;i=int(i);j=int(j);u=fx*fx*fx*(fx*(fx*6-15)+10);v=fy*fy*fy*(fy*(fy*6-15)+10)
    a=g2(h3(i,j,0,s),fx,fy);b=g2(h3(i+1,j,0,s),fx-1,fy);c=g2(h3(i,j+1,0,s),fx,fy-1);d=g2(h3(i+1,j+1,0,s),fx-1,fy-1)
    return (a+(b-a)*u+(c-a)*v+(a-b-c+d)*u*v)*1.5
@nb.njit(parallel=True,cache=True)
def fbm(X,Y,f,o,g,s,mode):
    out=np.empty(X.shape,np.float32); n=X.size; xr=X.ravel(); yr=Y.ravel(); q=out.ravel()
    for i in nb.prange(n):
        a=1.;v=0.;m=0.;fr=f
        for k in range(o):
            p=perlin(xr[i]*fr+17.3*k,yr[i]*fr-9.1*k,s+k)
            if mode==1: p=1-2*abs(p)
            elif mode==2: p=2*abs(p)-.5
            v+=a*p;m+=a;a*=g;fr*=2.03
        q[i]=v/m
    return out
@nb.njit(parallel=True,cache=True)
def facets(X,Y,f,s,tilt):
    """broken stone: every cell is a tilted plane; returns height, distance to the edge, cell id"""
    n=X.size; xr=X.ravel(); yr=Y.ravel(); H=np.empty(n,np.float32); E=np.empty(n,np.float32); I=np.empty(n,np.float32)
    for q in nb.prange(n):
        x=xr[q]*f;y=yr[q]*f;i=int(math.floor(x));j=int(math.floor(y));d1=1e9;d2=1e9;hh=0.;idv=0.;bx=0.;by=0.
        for a in range(-1,2):
            for b in range(-1,2):
                h=h3(i+a,j+b,1,s);h2=h3(i+a,j+b,2,s);px=i+a+(h&65535)/65535.;py=j+b+(h>>16)/65535.;dx=x-px;dy=y-py;d=dx*dx+dy*dy
                if d<d1: d2=d1;d1=d;tx=((h2&1023)/1023.-.5)*tilt;ty=(((h2>>10)&1023)/1023.-.5)*tilt;o=((h2>>20)&1023)/1023.-.5;hh=dx*tx+dy*ty+o*.35*tilt;idv=((h2>>12)&4095)/4095.
                elif d<d2: d2=d
        H[q]=hh;E[q]=math.sqrt(d2)-math.sqrt(d1);I[q]=idv
    return H.reshape(X.shape),E.reshape(X.shape),I.reshape(X.shape)

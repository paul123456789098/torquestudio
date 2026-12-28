from ptx import *
n=512; r=4; N=n*r
rg=np.random.default_rng(5); W=np.fft.rfft2(rg.standard_normal((N,N)).astype(np.float32)); fy=np.fft.fftfreq(N)[:,None]*N; fx=np.fft.rfftfreq(N)[None,:]*N; k=np.sqrt(fx*fx+fy*fy); k0=np.where(k==0,1,k)
g=k0**-2.1*np.exp(-(k0/13.)**2)*(k>1.5); h=np.fft.irfft2(W*g,s=(N,N)); h/=h.std()
gy=(np.roll(h,-1,0)-np.roll(h,1,0))*.5*N; gx=(np.roll(h,-1,1)-np.roll(h,1,1))*.5*N
y,x=np.mgrid[0:N,0:N].astype(np.float32); d=.0065
X=np.mod(x/r-gx*d*n/ (2*np.pi)*.62,n); Y=np.mod(y/r-gy*d*n/(2*np.pi)*.62,n)
H=np.histogram2d(Y.ravel(),X.ravel(),bins=n,range=((0,n),(0,n)))[0].astype(np.float32)/(r*r); H=blur(H,.8); print(H.min(),H.max(),H.mean(),np.quantile(H,[.5,.9,.99]))
o=np.clip((H-.55)/3.2,0,1)**.8; cv2.imwrite('caus.png',(o*255).astype(np.uint8)); cv2.imwrite('/home/claude/w/app/assets/tex/caus.webp',(o*255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,82])

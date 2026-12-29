# the first screen: the place itself comes from one long exposure (AP), the frames of the loop bring only what moves in it.  python3 hero.py [test]
import sys; from assets import *; from steady import layers; import still
U='/mnt/user-data/uploads/claude-blend/out/re_tx/film/'; FR=list(range(-120,0,4)); S=lambda f:U+f'A9_{f:04d}.exr'
B=lambda x,s:cv2.GaussianBlur(x,(0,0),s)
def sheet(y,m,W,H,TH,dw,dh,q,out):
    # the picture with its distance map under it, laid out as in the reel, at any size
    k=W/2560; b=np.zeros((round(1760*k),W,3),'uint8'); b[:round(1400*k)]=np.clip(y*255+.5,0,255); s=np.zeros((360,2560),'uint8'); s[8:358,:640]=pack.depth8(m,.5,206,640,350); b[round(1400*k):]=cv2.resize(s,(W,b.shape[0]-round(1400*k)),interpolation=cv2.INTER_NEAREST)[...,None]; cv2.imwrite(out,b[...,::-1],[cv2.IMWRITE_WEBP_QUALITY,q]); print(os.path.basename(out),b.shape,os.path.getsize(out)//1000,'KB',flush=True); return b
def main(test):
    hz=np.median(np.stack([F.hazeof(F.load(S(f))[0]) for f in FR]),0).astype('f'); W=3456; H=1890
    if test: P=cv2.resize(np.load('/tmp/longR.npy'),(W,H),interpolation=cv2.INTER_CUBIC); m=cv2.resize(np.load('/tmp/longM.npy'),(W,H),interpolation=cv2.INTER_NEAREST)
    else: a,n,m=layers(U+'AP_-120.exr'); n=np.minimum(n,4*a+.3); P=a+(n-a)*float(os.environ.get('RAW','.35')); H,W=m.shape
    look=lambda x,m:F.film(F.glare(F.air(x,m,AIR,.5,206,hz=hz),m),EVB); y=look(np.maximum(P,0),m); np.save('/home/claude/work/film/place.npy',y.astype('f2'))
    sheet(y,m,W,H,0,0,0,int(os.environ.get('Q','84')),OUT+'a0.webp'); y2=cv2.resize(y,(2560,1400),interpolation=cv2.INTER_AREA); m2=cv2.resize(m,(2560,1400),interpolation=cv2.INTER_NEAREST); b=sheet(y2,m2,2560,1400,0,0,0,80,'/tmp/a0_2560.webp')
    meta=json.load(open(MP)); r=meta['reels']['A']; r['plate']='a0'; r['hq']=1; q=meta['reels']['Am']; x0=int(round(q['cr'][0]*2560)); cw=q['cw']; c=np.zeros((1760,cw,3),'uint8'); c[:1400]=b[:1400,x0:x0+cw]; a=int(round(x0*r['dw']/2560)); d=b[1408:1758,a:a+int(round(cw*r['dw']/2560))]; c[1408:1758,:q['dw']]=cv2.resize(d,(q['dw'],q['dh']),interpolation=cv2.INTER_NEAREST); cv2.imwrite(OUT+'a0m.webp',c[...,::-1],[cv2.IMWRITE_WEBP_QUALITY,80]); q['plate']='a0m'; q['hq']=1; print('a0m',os.path.getsize(OUT+'a0m.webp')//1000,'KB'); json.dump(meta,open(MP,'w'),separators=(',',':'))
    # the very first picture, put together the same way as the page does it
    x,mf=F.load(S(-120)); f=cv2.resize(look(x,mf),(W,H),interpolation=cv2.INTER_CUBIC); l,le=B(f,2.4),B(y,2.4); w=np.clip((np.abs(l-le).max(2)-.05)/.07,0,1); w=w*w*(3-2*w); df,dp=(cv2.resize(F.dist(q_,.5,206),(W,H),interpolation=cv2.INTER_NEAREST) for q_ in (mf,m)); hid=cv2.dilate((df<dp*.965-.35).astype('uint8'),np.ones((9,9),'uint8')).astype('f'); w=np.maximum(w,np.minimum(B(hid,1.5)*1.6,1))[...,None]; o=np.clip(y*(l+.03)/(le+.03),0,1)*(1-w)+f*w
    cv2.imwrite('/home/claude/work/film/still_hi.webp',(np.clip(o,0,1)*255+.5).astype('uint8')[...,::-1],[cv2.IMWRITE_WEBP_QUALITY,101]); o=cv2.resize(o,(3024,round(H*3024/W)),interpolation=cv2.INTER_AREA); cv2.imwrite('/tmp/still_src.webp',(np.clip(o,0,1)*255+.5).astype('uint8')[...,::-1],[cv2.IMWRITE_WEBP_QUALITY,101]); still.bake('/tmp/still_src.webp',OUT+'still.webp')
main('test' in sys.argv)

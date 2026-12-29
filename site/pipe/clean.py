# the first scene once more, with nothing falling: put together from the frames themselves, for every place the balls hide in both neighbouring frames
import sys; from assets import *
def clean(s,fr,look,near,far,n,W=2560,H=1400,dw=640,dh=350,crops=()):
    dm=None
    for f in fr:
        m=F.load(s(f))[1]; m=cv2.resize(m,(W,H),interpolation=cv2.INTER_NEAREST) if m.shape[1]!=W else m; dm=m.copy() if dm is None else np.maximum(dm,m)
    far_=F.dist(dm,near,far); pics=[]; oks=[]; k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(int(W*.014)|1,)*2)
    for f in fr:
        x,m=F.load(s(f)); y=look(f,x,m)
        if y.shape[1]!=W: y=cv2.resize(y,(W,H),interpolation=cv2.INTER_CUBIC); m=cv2.resize(m,(W,H),interpolation=cv2.INTER_NEAREST)
        d=F.dist(m,near,far); hid=(((d<far_*.965-.35))).astype('uint8'); hid=cv2.morphologyEx(hid,cv2.MORPH_OPEN,np.ones((5,5),'uint8')); oks.append(cv2.dilate(hid,k)==0); pics.append(np.clip(y*255+.5,0,255).astype('uint8'))
    pics=np.stack(pics); oks=np.stack(oks); out=np.zeros((H,W,3),'f'); n_=oks.sum(0); print('never seen clean',(n_==0).mean(),'seen less than 5 times',(n_<5).mean())
    for a in range(0,H,50):
        q=pics[:,a:a+50].astype('f'); g=oks[:,a:a+50]; q=np.where((g|(n_[a:a+50]==0))[...,None],q,np.nan); out[a:a+50]=np.nanmedian(q,0)
    TH=H+8+dh; TH+=(-TH)%16; b=np.zeros((TH,W,3),'uint8'); b[:H]=np.clip(out+.5,0,255); b[H+8:H+8+dh,:dw]=pack.depth8(dm,near,far,dw,dh)[...,None]; return b
if __name__=='__main__':
    U='/mnt/user-data/uploads/claude-blend/out/re_tx/film/'; k=sys.argv[1] if len(sys.argv)>1 else 'A'; fr=list(range(-120,0,4)); s=lambda f:U+f'{k}_{f:04d}.exr'
    b=clean(s,fr,still_air(s,fr),.5,206,'A'); np.save('/home/claude/work/film/clean.npy',b); meta=json.load(open(MP)); W=b.shape[1]; r=meta['reels']['A']; H=r['h']
    cv2.imwrite(OUT+'a0.webp',b[...,::-1],[cv2.IMWRITE_WEBP_QUALITY,82]); r['plate']='a0'; print('a0',os.path.getsize(OUT+'a0.webp'))
    if 'Am' in meta['reels']:
        q=meta['reels']['Am']; x0=int(round(q['cr'][0]*W)); cw=q['cw']; c=np.zeros((b.shape[0],cw,3),'uint8'); c[:H]=b[:H,x0:x0+cw]; a=int(round(x0*r['dw']/W)); d=b[H+8:H+8+r['dh'],a:a+int(round(cw*r['dw']/W))]; c[H+8:H+8+r['dh'],:q['dw']]=cv2.resize(d,(q['dw'],q['dh']),interpolation=cv2.INTER_NEAREST)
        cv2.imwrite(OUT+'a0m.webp',c[...,::-1],[cv2.IMWRITE_WEBP_QUALITY,78]); q['plate']='a0m'; print('a0m',os.path.getsize(OUT+'a0m.webp'))
    json.dump(meta,open(MP,'w'),separators=(',',':'))

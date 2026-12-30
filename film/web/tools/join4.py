# the new part of a room laid into the frame it belongs to, with a soft seam on the bare wall
import sys,os,json,shutil,numpy as np,cv2; sys.path.insert(0,'/home/claude/og/film/lab'); import exr
F='/home/claude/og/film/'; O=F+'final4/bay/'; P=F+'final3/bay/'
def join(k,box,fe=40):
    a=exr.read(P+'%d.exr'%k); b=exr.read(O+'part_%d.exr'%k); C=np.nan_to_num(exr.rgb(a,'Combined')).astype(np.float32).copy(); M=np.nan_to_num(a['ViewLayer.con.X']).astype(np.float32).copy(); c=np.nan_to_num(exr.rgb(b,'Combined')).astype(np.float32); m=np.nan_to_num(b['ViewLayer.con.X']).astype(np.float32); H,W=M.shape; h,w=m.shape; x=int(box[0]*W); y=H-int(round(box[3]*H)); best=None
    for dy in(-1,0,1):       # the border is cut on whole points: find on which
        for dx in(-1,0,1):
            yy,xx=y+dy,x+dx
            if yy<0 or xx<0 or yy+h>H or xx+w>W: continue
            e=np.abs(np.log(C[yy:yy+h:7,xx:xx+w:7]+.02)-np.log(c[::7,::7]+.02)).mean()
            if best is None or e<best[0]: best=(e,yy,xx)
    e,y,x=best; t=np.minimum.outer(np.r_[np.arange(h//2),np.arange(h-h//2)[::-1]],np.r_[np.arange(w//2),np.arange(w-w//2)[::-1]]); g=np.clip(t/fe,0,1).astype(np.float32); g=g*g*(3-2*g)
    if x<=1: g[:,:fe]=np.maximum(g[:,:fe],np.clip(np.r_[np.arange(h//2),np.arange(h-h//2)[::-1]]/fe,0,1)[:,None])
    q=np.s_[y:y+h,x:x+w]; w_=(M[q]>.95)&(m>.95)&(g>.02)&(g<.98); r=np.median(C[q][w_]/np.maximum(c[w_],1e-5),0) if w_.sum()>500 else np.ones(3); C[q]=C[q]*(1-g[...,None])+c*g[...,None]; M[q]=M[q]*(1-g)+m*g; np.savez(O+'%d.npz'%k,c=C.astype(np.float16),con=M.astype(np.float16)); [shutil.copy(P+'%d.%s'%(k,s),O) for s in('npy','json') if os.path.exists(P+'%d.%s'%(k,s))]; print('joined',k,'at',x,y,'seam',r.round(3),flush=True)
if __name__=='__main__': join(int(sys.argv[1]),[float(q) for q in sys.argv[2].split(',')])

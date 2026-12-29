"""python3.13 t/loss.py take key[,key...] x,y,w,h [reel dir] : the frame before and after packing, 1:1, side by side (light added up over the keys)"""
import sys,json,subprocess,os,numpy as np,cv2; sys.path.insert(0,'/home/claude/film'); from encode import light,enc,A_,M_; from grade import load
n,K,R=sys.argv[1],[int(x) for x in sys.argv[2].split(',')],[int(x) for x in sys.argv[3].split(',')]; D=sys.argv[4] if len(sys.argv)>4 else '/tmp/reelw'; SRC=sys.argv[5] if len(sys.argv)>5 else '/tmp/fin'
dec=lambda e:(np.exp2(e*np.log2(1+A_*M_))-1)/A_
m=json.load(open('%s/%s.json'%(D,n))); b=open('%s/%s.bin'%(D,n),'rb').read(); q=np.cumsum([0]+m['c']); import glob
J=sorted(glob.glob('%s/%s/[0-9]*.json'%(SRC,n)))
import struct
def ivf(P):
    h=b'DKIF'+struct.pack('<HHIHHIIII',0,32,0x31305641,m['w'],m['h'],24,1,len(P),0); return h+b''.join(struct.pack('<IQ',len(p),i)+p for i,p in enumerate(P))
def dc(k):
    g=k//m['gop']*m['gop']; P=[b[q[i]:q[i+1]] for i in range(g,k+1)]; open('/tmp/_d.ivf','wb').write(ivf(P)); r=subprocess.run(['ffmpeg','-v','error','-i','/tmp/_d.ivf','-vf','scale=in_color_matrix=bt709:in_range=limited:flags=accurate_rnd+full_chroma_int+bicubic,format=rgb48le','-f','rawvideo','-'],capture_output=True).stdout; f=np.frombuffer(r,np.uint16).reshape(-1,m['h'],m['w'],3); return dec(f[-1].astype(np.float32)/65535)
x,y,w,h=R; A=0;B=0
for k in K:
    L=load(J[k][:-5]+'.exr'); L=L['RGB'] if 'RGB' in L else np.stack([L[c] for c in 'RGB'],-1); A=A+dec(enc(light(L)))[y:y+h,x:x+w]; B=B+dc(k)[y:y+h,x:x+w]
t=lambda L:(np.clip(1-np.exp(-L*1.5),0,1)**(1/2.2)*255).astype(np.uint8)[...,::-1]
a,c=t(A),t(B); print('kb',[round(m['c'][k]/1024,1) for k in K],'psnr %.2f'%(10*np.log10(255**2/np.mean((a.astype(float)-c)**2))))
S=int(os.environ.get('S','1')); o=np.hstack([a,np.zeros((h,6,3),np.uint8),c]); cv2.imwrite('look/loss_%s.png'%n,cv2.resize(o,None,fx=S,fy=S,interpolation=cv2.INTER_NEAREST))

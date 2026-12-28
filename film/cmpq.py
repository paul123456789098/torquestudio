import subprocess,cv2,numpy as np,sys
src='/home/claude/work/campa_fr/a%03d.jpg'
def dec(p,ids):
    o={}; 
    r=subprocess.run(['ffmpeg','-v','error','-i',p,'-vf','select='+'+'.join(f'eq(n\\,{i})' for i in ids)+',crop=1920:1080:0:0,scale=in_range=tv:out_range=full:in_color_matrix=bt709','-vsync','0','-pix_fmt','rgb24','-f','rawvideo','-'],capture_output=True).stdout; a=np.frombuffer(r,np.uint8).reshape(-1,1080,1920,3); return a
ids=[5,33,64,95,121]
S=[cv2.imread(src%(16+i))[:,:,::-1] for i in ids]
for p in sys.argv[1:]:
    a=dec(p,ids); e=[]; g=[]
    for x,y in zip(a,S):
        d=x.astype(float)-y; e.append((d**2).mean()); hx=x.astype(float).mean(-1); hy=y.astype(float).mean(-1); m=hy>18; hf=lambda q:q-cv2.GaussianBlur(q,(0,0),2); g.append((hf(hx)[m]**2).mean()/(hf(hy)[m]**2).mean())
    print(p,'psnr %.2f'%(10*np.log10(65025/np.mean(e))),'detail kept %.3f'%np.mean(g))

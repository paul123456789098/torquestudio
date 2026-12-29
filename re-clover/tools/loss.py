# how much a reel lost on the way: python3.13 loss.py name [name ...]
import sys,subprocess,glob,os,cv2,numpy as np,json
for n in sys.argv[1:]:
    m=json.load(open(f'/home/claude/w2/media/{n}.json')); W,H=m['w'],m['h']; r=subprocess.run(['ffmpeg','-loglevel','error','-f','obu','-i',f'/home/claude/w2/media/{n}.av1','-f','rawvideo','-pix_fmt','rgb48le','-'],capture_output=True).stdout; a=np.frombuffer(r,np.uint16).reshape(-1,H,W,3)
    fr=sorted(glob.glob(f'/tmp/gr_{n}/*_{W}.png')) or sorted(glob.glob(f'/tmp/gr_{n}/*.png')); o=[]
    for i in range(0,min(len(a),len(fr)),max(1,len(fr)//5)):
        s=cv2.imread(fr[i],-1)[...,::-1].astype(np.float32); d=(a[i].astype(np.float32)-s)/257; e=np.abs(d); o.append((os.path.basename(fr[i])[:3],round(float(10*np.log10(255**2/np.mean(d*d))),1),round(float(np.percentile(e,99)),1)))
    print(n,sum(m['len'])//1024,'KB',o)

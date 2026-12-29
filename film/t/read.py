# contrast of every line against what lies behind it. python3 t/read.py dir [limit]: worst first. big letters (24 px and more) need 4.5 here, small ones 7
import sys,json,re,cv2,numpy as np
D=sys.argv[1]; N=int(sys.argv[2]) if len(sys.argv)>2 else 40; lin=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4); lum=lambda rgb:(lin(rgb)*np.array([.2126,.7152,.0722])).sum(-1); out={}; small={}
for P in json.load(open(D+'/lines.json')):
    im=cv2.imread('%s/%06d.png'%(D,P['y']))[...,::-1].astype(np.float32)/255; H,W=im.shape[:2]; Lm=lum(im)
    for r in P['R']:
        x0,x1,y0,y1=[int(round(v)) for v in (max(0,r['x']),min(W,r['x']+r['w']),max(0,r['y']+r['h']*.12),min(H,r['y']+r['h']*.88))]
        if x1-x0<3 or y1-y0<3: continue
        q=[float(v) for v in re.findall(r'[\d.]+',r['c'])]; al=q[3] if len(q)>3 else 1.; bg=im[y0:y1,x0:x1].reshape(-1,3); fg=np.array(q[:3])/255; fg=fg*al*r['a']+bg*(1-al*r['a']); a,b=lum(fg),Lm[y0:y1,x0:x1].ravel(); c=(np.maximum(a,b)+.05)/(np.minimum(a,b)+.05); w=float(np.percentile(c,6)); busy=float(np.std(cv2.GaussianBlur(Lm[y0:y1,x0:x1],(0,0),1.)**.45))
        need=4.5 if r['z']>=24 else 7.; k=(r['t'],r['k']); v=w/need
        if k not in out or v<out[k][0]: out[k]=(v,w,P['y'],r['z'],busy,r['k'],int(r['x']),int(r['y']))
        small[round(r['z'],1)]=small.get(round(r['z'],1),0)+1
R=sorted(out.items(),key=lambda x:x[1][0]); bad=[q for q in R if q[1][0]<1]; print(len(R),'lines,',len(bad),'below the mark; smallest sizes',sorted(small)[:4])
for (t,_),(v,w,y,z,bz,k,x,yy) in R[:N]: print('%5.1f:1  %4.1fpx  y=%-6d at %4d,%-4d noise %.3f  %-14s %s'%(w,z,y,x,yy,bz,k[:14],t))

# the outline of the sign (red) and of the face of the beam (green), a picture of its own: sign.py folder_c shot frame raw_frame.exr last_row
import sys,json,numpy as np,cv2; sys.path.insert(0,'/home/claude/w/blend'); from see import load
B='/home/claude/w/bh/claude-blend/out/re_causa/film/'; d,n,k,raw,row=sys.argv[1],sys.argv[2],int(sys.argv[3]),sys.argv[4],int(sys.argv[5]); PT=n.startswith('pt_'); W,H=(896,1792) if PT else (2112,1152)
ch=load(raw); a=np.zeros([v for q,v in ch.items() if 'Index' in q][0].shape,np.float32) if PT else np.clip(np.load(B+d+'/sign.npy')[...,3].astype(np.float32),0,1); i=np.rint([v for q,v in ch.items() if 'Index' in q][0]).astype(int); b=(i==10).astype(np.float32); sg=((i>=12)&(i<=15))|(i==50)
b=cv2.morphologyEx(b,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)); xs=np.where(b.any(0))[0]; L,R=xs.min(),xs.max(); inn=b[:,L+16:R-15]; inn=np.pad(inn,((0,0),(L+16,b.shape[1]-R+15)),mode='edge'); g1=cv2.GaussianBlur(inn,(31,1),5.,sigmaY=.01); ed=b[int(row)-45:int(row)-8].mean(0); g=g1*ed[None]; ys=np.where(b.any(1))[0]; g[:ys.min()-3]=0; g[row:]=0
f=lambda m:cv2.resize(m.astype(np.float32),(W,H),interpolation=cv2.INTER_AREA); a,g=f(a),f(g); OFF=0
if PT: # the beam goes on beyond the picture
    mm=json.load(open(raw.replace('.exr','.json'))); h_=(13.40-abs(mm['cam'][0][3])*0)/((24-1.2-mm['cam'][1][3])*36/mm['lens'])*W; OFF=int(h_-W/2)+4; g=np.pad(g,((0,0),(OFF,OFF)),mode='edge'); X=np.arange(g.shape[1])-OFF+.5; g=g*np.clip(h_-np.abs(X-W/2)+.5,0,1)[None]; a=np.zeros_like(g)
m=np.maximum(a,g); ys,xs=np.where(m>.004); p=8
x0,x1,y0,y1=max(0,xs.min()-p),min(m.shape[1],xs.max()+p+1),max(0,ys.min()-p),min(H,ys.max()+p+1); q=lambda v:(v[y0:y1,x0:x1]*255+.5).astype(np.uint8)
D='site/data_pt/'+n[3:] if PT else 'site/data/'+n; cv2.imwrite(f'{D}-sign.webp',cv2.merge([q(a)*0,q(g),q(a)]),[cv2.IMWRITE_WEBP_QUALITY,101]); json.dump(dict(k=k,r=[float((x0-OFF)/W),float(y0/H),float((x1-x0)/W),float((y1-y0)/H)]),open(f'{D}-sign.json','w'))
import os; print(n,x0,x1,y0,y1,os.path.getsize(f'{D}-sign.webp')//1024,'KB'); c=g[:,min(1000,g.shape[1]//2+90)]; r=np.where((c>.01)&(c<.99))[0]; print('edge',[(int(v),round(float(c[v]),2)) for v in r])

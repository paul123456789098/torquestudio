# the carved wall in its final layout. 1 rem of the page = U cm of stone
import numpy as np, cv2, json, sys
from scipy import ndimage as nd
from PIL import Image,ImageDraw,ImageFont
from noise import fbm,facets
U=.55; WR=94.5; HR=float(sys.argv[2]) if len(sys.argv)>2 else 97.
S=[['Agentic AI Solutions'],['Data Engineering'],['AI Governance & Security'],['Customer Experience','Transformation'],['Digital Product'],['CPG & Consumer Brands'],['Martech & Data Stack'],['Digital Transformation'],['AI Readiness Assessment'],['Supply Chain Analytics'],['Marketing Analytics']]
FS=5.5; PITCH=6.6; IN=5.45; Y0=24.; X0=3.; LS=-.032; WG=600
def build(px):
    W,H=WR*U,HR*U; w,h=int(round(W/px)),int(round(H/px)); SS=2; f=ImageFont.truetype('/home/claude/film/HG.ttf',int(round(FS*U/px*SS))); f.set_variation_by_axes([WG]); im=Image.new('L',(w*SS,h*SS)); d=ImageDraw.Draw(im); asc=f.getmetrics()[0]; em=FS*U/px*SS; y=Y0+.70*FS; pos=[]
    for it in S:
        q=[]
        for j,s in enumerate(it):
            if j: y+=IN
            x=(X0-.045*FS)*U/px*SS; yb=y*U/px*SS; x_=x
            for k,c in enumerate(s): d.text((x,yb-asc),c,font=f,fill=255); x+=f.getlength(s[:k+1])-f.getlength(s[:k])+LS*em
            q.append([round(y,3),round((x-x_)/SS*px/U,2)])
        pos.append(q); y+=PITCH
    m=cv2.resize(np.asarray(im),(w,h),interpolation=cv2.INTER_AREA).astype(np.float32)/255; del im; ins=cv2.distanceTransform((m>.5).astype(np.uint8),cv2.DIST_L2,5)*px; ins=nd.gaussian_filter(ins,.8)
    X,Y=np.meshgrid(np.arange(w,dtype=np.float32)*px,np.arange(h,dtype=np.float32)*px); dep=np.minimum(ins*1.7,.30); dep=dep*(1+.10*fbm(X,Y,1.1,3,.5,601,0))
    z=.085*fbm(X,Y,.06,4,.5,611,0)+.014*fbm(X,Y,.6,4,.55,621,0)+.0024*fbm(X,Y,5.,4,.6,631,0)+.0022*np.sin((X*.5+Y*.87)*7+3*fbm(X,Y,.3,3,.5,641,0))*(.5+.5*fbm(X,Y,.2,2,.5,651,0)); r=np.random.default_rng(3); chips=nd.gaussian_filter((r.random((h,w))>.999992).astype(np.float32),2.4); chips=np.clip(chips/chips.max()*1.6,0,1)*(.4+.6*np.clip(fbm(X,Y,3.,2,.5,681,0)+.5,0,1)); z=z-.020*chips
    edge=np.exp(-((ins-.014)/.022)**2)*(m>.02); z=z-.014*edge*np.clip(fbm(X,Y,6.,3,.6,671,0)*2,0,1); return (z-dep).astype(np.float32),pos,np.clip(dep/.16*255,0,255).astype(np.uint8)
if __name__=='__main__':
    px=float(sys.argv[1]); z,pos,dep=build(px); np.savez_compressed('data/wall2.npz',z=z,dep=dep,W=WR*U,H=HR*U); json.dump(dict(U=U,HR=HR,FS=FS,pos=pos),open('data/wall2.json','w')); print(z.shape,z.min(),z.max()); print(pos)

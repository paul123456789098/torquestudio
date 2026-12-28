import json,sys,numpy as np,cv2,post; from flow import *; from warp import mid; import exit as X
pl=[p for p in json.load(open('plan.json')) if p['name']=='exit'][0]; pl['spp']=1; sh=X.Shot(pl,False); S=pl['s']; g0=sh.set; sh.set=lambda f:g0(S[f]); fl=Flow(sh,640,360)
dev=lambda f:post.film(post.lens(post.load(f'exr/test/f{f:04d}.exr'),2.6,bloom=.08))
def go(a,b,m):
    f,zA,_=fl.go(a,b); g,zB,_=fl.go(b,a); f=sh.belt_flow(fl,a,b,f,S); g=sh.belt_flow(fl,b,a,g,S)
    for q in(f,g): q[np.abs(q).max(-1)>420]=0
    A,B,M=dev(a),dev(b),dev(m); I=mid(A,B,f,g,zA,zB,(m-a)/(b-a)); e=np.abs(I-M).mean(); e0=np.abs((A+B)/2-M).mean(); print(a,b,'error',round(e*255,2),'plain mix',round(e0*255,2),'max flow',np.abs(f).max().round(1)); return A,B,M,I
A,B,M,I=go(14,16,15); u=lambda x:(np.clip(x,0,1)*255).astype(np.uint8)[...,::-1]; cv2.imwrite('out/w1.jpg',np.vstack([np.hstack([u(M),u(I)]),np.hstack([u((A+B)/2),u(np.abs(I-M)*4)])]),[1,90])
if os.path.exists('exr/test/f0018.exr'): A,B,M,I=go(14,18,16); cv2.imwrite('out/w2.jpg',np.hstack([u(M),u(I)]),[1,90])

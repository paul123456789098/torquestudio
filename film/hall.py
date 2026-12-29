"""the turning table with nothing on it: put together from the places of all its photographs where the frame is not in the way"""
import turn as T, post, cv2, numpy as np, os; from flow import Flow; from PIL import Image
A=[float(x) for x in range(-100,101,10)]; W,H=1600,900; S=np.zeros((H,W,3)); N=np.zeros((H,W,1)); far=np.zeros((H,W),np.float32)
for n in T.X.ORDER:
    sh=T.Shot(dict(id=n,w=W,h=H,spp=1,a=A),False); fl=Flow(sh,640,360); nm=np.array([o.name.startswith(n) for o in fl.ob]); own=nm[fl.to]
    for i in range(0,21,2):
        I=fl.state(i)['I']; m=np.where(I>=0,own[np.maximum(I,0)],False).astype(np.uint8); m=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(17,17))); m=cv2.resize(m,(W,H),interpolation=cv2.INTER_NEAREST); w=(1-m)[...,None]*1.
        x=post.load(f'exr/turn_{n}/f{i*2:04d}.exr'); y=post.film(post.lens(x,1.9,bloom=.07),con=1.4); S+=y*y*w; N+=w
    print(n,'left',int((N<1).sum()),flush=True)
c=np.sqrt(S/np.maximum(N,1)); o=(c*255+.5).astype(np.uint8); hole=(N[...,0]<1).astype(np.uint8); o=cv2.inpaint(o,hole,9,cv2.INPAINT_TELEA) if hole.any() else o; Image.fromarray(o).resize((1280,720),Image.LANCZOS).save('../assets/hall0.webp',quality=70,method=6); cv2.imwrite('../prev/hall0.jpg',o[...,::-1]); print(os.path.getsize('../assets/hall0.webp'))

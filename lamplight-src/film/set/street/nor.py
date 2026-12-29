# normal maps of the street come as two channels: rebuild the third
import glob,os,numpy as np
from PIL import Image
from concurrent.futures import ProcessPoolExecutor
S='/home/claude/lib/bistro/'
import json
U=sorted(set(i['uri'] for i in json.load(open(S+'bistro-avif.gltf'))['images'] if 'ddna' in i['uri']))
def one(u):
    n=u.replace('/','__')[:-5]
    im=Image.open(S+u).convert('RGB')
    for d,mx in(('t2k',2048),('t512',512)):
        r=max(im.size)/mx; x=im if r<=1 else im.resize((int(im.size[0]/r),int(im.size[1]/r)),Image.LANCZOS)
        a=np.asarray(x).astype(np.float32)/127.5-1; xy=a[...,:2]; m=np.sqrt((xy**2).sum(-1,keepdims=True)); xy=xy/np.maximum(1,m/.98); z=np.sqrt(np.maximum(0,1-(xy**2).sum(-1)))
        o=np.concatenate([xy,z[...,None]],-1); Image.fromarray(np.clip(o*127.5+127.5+.5,0,255).astype(np.uint8)).save(f'/home/claude/lib/{d}/{n}.jpg',quality=95,subsampling=0)
    return n
if __name__=='__main__':
    with ProcessPoolExecutor(3) as ex: print(len(list(ex.map(one,U))))

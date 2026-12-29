# street scene textures: AVIF -> half size PNG/JPG for tests here, full size for the final render
import json,os,sys
from PIL import Image
from concurrent.futures import ProcessPoolExecutor
S='/home/claude/lib/bistro/'; g=json.load(open(S+'bistro-avif.gltf'))
def one(u):
    n0=u.replace('/','__')[:-5]
    if os.path.exists(f'/home/claude/lib/t512/{n0}.jpg'): return [u,'done']
    try: im=Image.open(S+u); im.load()
    except Exception as e:
        import subprocess
        t='/tmp/av_%d.png'%os.getpid(); r=subprocess.run(['ffmpeg','-y','-v','error','-i',S+u,'-frames:v','1',t],capture_output=True)
        if r.returncode: return [u,'FAIL',str(e)[:60],r.stderr.decode()[:80]]
        im=Image.open(t); im.load()
    n=u.replace('/','__')[:-5]; a=None
    info=[u,im.size,im.mode]
    if im.mode=='RGBA':
        a=im.getchannel('A'); lo,hi=a.getextrema(); info+= [lo,hi]
        if lo==hi: a=None
    rgb=im.convert('RGB')
    for d,mx,q in(('t2k',2048,92),('t512',512,90)):
        r=max(im.size)/mx; sz=im.size if r<=1 else (max(1,int(im.size[0]/r)),max(1,int(im.size[1]/r)))
        x=rgb if sz==im.size else rgb.resize(sz,Image.LANCZOS); x.save(f'/home/claude/lib/{d}/{n}.jpg',quality=q,subsampling=0)
        if a is not None:
            y=a if sz==im.size else a.resize(sz,Image.LANCZOS); y.save(f'/home/claude/lib/{d}/{n}__a.jpg',quality=q)
    return info
if __name__=='__main__':
    for d in('t2k','t512'): os.makedirs('/home/claude/lib/'+d,exist_ok=True)
    U=sorted(set(i['uri'] for i in g['images']))
    with ProcessPoolExecutor(3) as ex: R=list(ex.map(one,U))
    json.dump(R,open('/home/claude/lib/teximg.json','w'))
    print(len(R),sum(1 for r in R if len(r)>3 and r[3]!=r[4]))

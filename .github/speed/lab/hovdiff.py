import sys,glob
from PIL import Image,ImageChops,ImageStat
fs=sorted(glob.glob(sys.argv[1]+'-*.png'));prev=None;o=[]
for f in fs:
    im=Image.open(f).convert('RGB')
    o.append(f[-6:-4]+':'+str(round(sum(ImageStat.Stat(im).mean)/3,1))+('' if prev is None else '/'+str(round(sum(ImageStat.Stat(ImageChops.difference(im,prev)).mean)/3,1))))
    prev=im
print(' '.join(o))
w,h=Image.open(fs[0]).size;n=min(len(fs),24);c=6
s=Image.new('RGB',((w+4)*c,(h+4)*((n+c-1)//c)),'#ff00ff')
for i in range(n): s.paste(Image.open(fs[i]).convert('RGB'),((i%c)*(w+4),(i//c)*(h+4)))
s.save(sys.argv[2]);print(s.size)

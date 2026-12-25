import sys,os
from PIL import Image
a,b,out,ys=sys.argv[1],sys.argv[2],sys.argv[3],sys.argv[4].split(',')
cols=int(sys.argv[5]) if len(sys.argv)>5 else 3
w,h=(int(x) for x in (sys.argv[6].split('x') if len(sys.argv)>6 else ('500','273')))
n=len(ys);rows=(n+cols-1)//cols
s=Image.new('RGB',((w+4)*cols,(h*2+10)*rows),'#ff00ff')
for i,y in enumerate(ys):
    for k,p in enumerate([a,b]):
        f=f'{p}-{y}.png'
        if os.path.exists(f): s.paste(Image.open(f).convert('RGB').resize((w,h)),((i%cols)*(w+4),(i//cols)*(h*2+10)+k*(h+2)))
s.save(out);print(s.size)

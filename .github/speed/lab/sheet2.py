import sys
from PIL import Image
out,ys=sys.argv[1],sys.argv[2].split(',')
W,H=Image.open(f'/tmp/x-new-{ys[0]}.png').size;w,h=W//2,H//2
s=Image.new('RGB',(w*2+8,(h+8)*len(ys)),'#ff00ff')
for r,y in enumerate(ys):
  for c,k in enumerate(['old','new']):
    try: s.paste(Image.open(f'/tmp/x-{k}-{y}.png').convert('RGB').resize((w,h)),(c*(w+8),r*(h+8)))
    except Exception as e: print(e)
s.save(out);print(s.size)

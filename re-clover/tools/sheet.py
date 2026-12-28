import sys
from PIL import Image
out,cols,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); fs=sys.argv[4:]; ims=[Image.open(f).convert('RGB') for f in fs]; h=int(ims[0].height*w/ims[0].width); rows=(len(ims)+cols-1)//cols; S=Image.new('RGB',(cols*w+(cols-1)*8,rows*h+(rows-1)*8),(255,0,90))
for i,im in enumerate(ims): S.paste(im.resize((w,h),Image.LANCZOS),((i%cols)*(w+8),(i//cols)*(h+8)))
S.save(out,quality=86)

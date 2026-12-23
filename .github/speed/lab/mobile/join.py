import sys
from PIL import Image
# join.py out.png h files...   files side by side
out,h=sys.argv[1],int(sys.argv[2]);ims=[Image.open('/home/claude/w/orch/at/'+f+'.png').convert('RGB') for f in sys.argv[3:]]
ims=[i.resize((round(i.width*h/i.height),h)) for i in ims];W=sum(i.width+10 for i in ims)-10
im=Image.new('RGB',(W,h),(255,0,255));x=0
for i in ims: im.paste(i,(x,0));x+=i.width+10
im.save('/home/claude/w/orch/at/'+out);print(im.size)

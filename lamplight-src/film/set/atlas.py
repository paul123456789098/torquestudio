from PIL import Image
G=['velvet-sevens','cherry-fuse','gold-alley','rooftop-raccoon']; W,H=2304,1536; A=Image.new('RGB',(W,H*4))
for k,g in enumerate(G):
    im=Image.open(f'/home/claude/up/{g}.jpg').convert('RGB'); w,h=im.size; r=max(W/w,H/h); im=im.resize((round(w*r),round(h*r)),Image.LANCZOS); x=(im.size[0]-W)//2; y=(im.size[1]-H)//2; A.paste(im.crop((x,y,x+W,y+H)),(0,H*(3-k)))
A.save('/home/claude/film/atlas.jpg',quality=92,subsampling=0)

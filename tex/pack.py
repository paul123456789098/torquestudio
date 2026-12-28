# raw tiles to grey WebP
import numpy as np, cv2, os, sys
D='/home/claude/re-lucky/web/data/tex/'; T=[('cloth_h',2048,84),('wear_s',2048,78),('wear_m',2048,80),('wear_d',2048,80),('leather_h',2048,82),('veneer_h',2048,84),('foil_h',1024,84),('powder_h',1024,80),('suede_h',1024,80),('chip_h',1024,92)]; s=0
for n,N,q in T:
    if len(sys.argv)>1 and n not in sys.argv[1:]: continue
    i=np.fromfile(f'/home/claude/w/tx/{n}.raw',np.uint8).reshape(N,N); f=D+n+'.webp'; cv2.imwrite(f,cv2.merge([i,i,i]),[cv2.IMWRITE_WEBP_QUALITY,q]); s+=os.path.getsize(f); print(n,os.path.getsize(f)//1024,'KB')
print(s//1024,'KB')

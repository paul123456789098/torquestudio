# lossless tiles (tex/tiles/*.png, or fresh *.raw from the C programs) and the wood sheet to the WebP the page loads. pack.py [name …]
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); TMP=os.environ.get('OUT',ROOT+'/out'); os.makedirs(TMP,exist_ok=True)
import numpy as np, cv2, os, sys
sys.path.insert(0,ROOT+'/tools'); import originals; os.makedirs(ROOT+'/tex/tiles',exist_ok=True)
D=ROOT+'/web/data/tex/'; Q=ROOT+'/tex/tiles/'; T=[('cloth_h',2048,84),('wear_s',2048,78),('wear_m',2048,80),('wear_d',2048,80),('leather_h',2048,82),('veneer_h',2048,84),('foil_h',1024,84),('powder_h',1024,80),('suede_h',1024,80),('chip_h',1024,92)]; s=0
for n,N,q in T:
    if len(sys.argv)>1 and n not in sys.argv[1:]: continue
    r=Q+n+'.raw'
    if os.path.exists(r): cv2.imwrite(Q+n+'.png',np.fromfile(r,np.uint8).reshape(N,N),[cv2.IMWRITE_PNG_COMPRESSION,9]); os.remove(r)
    originals.need(n)
    i=cv2.imread(Q+n+'.png',0); assert i.shape==(N,N); f=D+n+'.webp'; cv2.imwrite(f,cv2.merge([i,i,i]),[cv2.IMWRITE_WEBP_QUALITY,q]); s+=os.path.getsize(f); print(n,os.path.getsize(f)//1024,'KB')
for n,q in (('wood_alb',84),('wood_lean',88)):   # colour of the veneer, and how its fibres lean
    if len(sys.argv)>1 and n not in sys.argv[1:]: continue
    k={'wood_alb':'wood_alb','wood_lean':'wood_aux'}[n]; originals.need(k); i=cv2.imread(ROOT+f'/tex/{k}.png'); i=cv2.resize(i[...,1],(1024,1024),interpolation=cv2.INTER_AREA) if n=='wood_lean' else i; f=D+n+'.webp'; cv2.imwrite(f,i,[cv2.IMWRITE_WEBP_QUALITY,q]); s+=os.path.getsize(f); print(n,os.path.getsize(f)//1024,'KB')
print(s//1024,'KB')

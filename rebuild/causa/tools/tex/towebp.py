import cv2,sys,os
O='/home/claude/w/app/assets/tex/'; os.makedirs(O,exist_ok=True)
def w(src,dst,q,size=None):
    a=cv2.imread(src,cv2.IMREAD_UNCHANGED); 
    if size: a=cv2.resize(a,size,interpolation=cv2.INTER_AREA)
    cv2.imwrite(O+dst,a,[cv2.IMWRITE_WEBP_QUALITY,q]); print(dst,a.shape,os.path.getsize(O+dst)//1024,'KB')
import numpy as np
v=cv2.imread('verm_n.png'); h=cv2.imread('verm_h.png',0); v[...,0]=h; cv2.imwrite('verm_nh.png',v) # B channel (blue) carries height
w('lime_c.png','lime_c.webp',86);w('lime_n.png','lime_n.webp',84);w('rock_c.png','rock_c.webp',84,(1536,1536));w('rock_n.png','rock_n.webp',86,(1536,1536));w('verm_nh.png','verm.webp',88)
w('wood_c.png','wood_c.webp',86);w('wood_n.png','wood_n.webp',80,(1536,1536));w('azul_c.png','azul_c.webp',88);w('azul_n.png','azul_n.webp',84,(1024,1024));w('gilt_c.png','gilt_c.webp',86);w('gilt_n.png','gilt_n.webp',86);w('sea_n.png','sea_n.webp',90);w('cloud.png','cloud.webp',88)

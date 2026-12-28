# a few stray texels of the machine's bake next to the rolled lip
import cv2
im=cv2.imread('out/machine_ao.png'); im[1384:1428,1417:1423]=255; cv2.imwrite('out/machine_ao.png',im)

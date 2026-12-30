# The lossless pictures of web/lossless/ back as the PNG files other scripts read: tex/tiles/*.png, tex/wood_alb.png, bakes/page/*.png. What is already there stays as it is.
# tex/wood_aux.png (the lean and the fibres of the veneer) is drawn again by tex/wood.py, byte for byte the same, 20 seconds
import os, sys, subprocess; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import cv2
P={**{'tex/'+n:f'tex/tiles/{n}.png' for n in 'cloth_h wear_s wear_m wear_d leather_h veneer_h foil_h powder_h suede_h chip_h'.split()},**{'tex/'+n:f'bakes/page/{n}.png' for n in 'top stat ground ground1b ground2 ground_m ground1b_m'.split()},'poster':'bakes/page/poster.png','poster_m':'bakes/page/poster_m.png','tex/wood_alb':'tex/wood_alb.png'}
def need(*names):
    for n,f in P.items():
        f=ROOT+'/'+f; s=ROOT+'/web/lossless/'+n+'.webp'
        if names and os.path.basename(n) not in names or os.path.exists(f) or not os.path.exists(s): continue
        os.makedirs(os.path.dirname(f),exist_ok=True); a=cv2.imread(s); a=a[...,0] if '/tiles/' in f else a; cv2.imwrite(f,a,[cv2.IMWRITE_PNG_COMPRESSION,6]); print('back',os.path.relpath(f,ROOT))
    if (not names or 'wood_aux' in names) and not os.path.exists(ROOT+'/tex/wood_aux.png'): subprocess.run([sys.executable,'wood.py','4096'],cwd=ROOT+'/tex',check=True)
if __name__=='__main__': need()

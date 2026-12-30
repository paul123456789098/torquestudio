# how the grain of wood_alb wanders, millimetres, so that the fine fibres can follow it. 512 x 512, sixteen bits in two channels
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); TMP=os.environ.get('OUT',ROOT+'/out'); os.makedirs(TMP,exist_ok=True)
import sys, numpy as np, cv2, re
src=open(ROOT+'/tex/wood.py').read(); src=src[:src.index("@nb.njit(parallel=True,fastmath=True)\ndef field")]; sys.argv=['x','512']; exec(src)
@nb.njit(parallel=True)
def f(N):
    o=np.zeros((N,N),np.float32)
    for j in nb.prange(N):
        for i in range(N): o[j,i]=warp((i+.5)/N*MM,(j+.5)/N*MM)
    return o
w=f(512); print(w.min(),w.max()); u=np.clip((w+16)/32*65535+.5,0,65535).astype(np.uint16); im=np.dstack([np.zeros_like(u),u&255,u>>8]).astype(np.uint8)   # BGR: hi in red, lo in green
cv2.imwrite(ROOT+'/tex/warp.png',im,[cv2.IMWRITE_PNG_COMPRESSION,9]); import os; print(os.path.getsize(ROOT+'/tex/warp.png')//1024,'KB')

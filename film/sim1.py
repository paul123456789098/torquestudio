exec(open('/home/claude/work/film/sim.py').read()); import time
for a in(8,20):
    C={f:colour(f) for f in(a,a+1,a+2)}
    for sp in(False,True):
        M2=pair(a,a+2,sp); M1=pair(a,a+1,sp)
        for F in(.25,.5,.75): T=colour(a+2*F); score(now(M2,C[a],C[a+2],F),T,f'{a} spread {sp} step 2 F{F}',f'/home/claude/work/prev/sim_{a}_2_{int(F*100)}.png'); cv2.imwrite(f'/home/claude/work/prev/sim_{a}_t_{int(F*100)}.png',(T[...,::-1]*255).astype(np.uint8))
        for F in(.25,.5,.75): T=colour(a+F); score(now(M1,C[a],C[a+1],F),T,f'{a} spread {sp} step 1 F{F}',f'/home/claude/work/prev/sim_{a}_1_{int(F*100)}.png'); cv2.imwrite(f'/home/claude/work/prev/sim_{a}_u_{int(F*100)}.png',(T[...,::-1]*255).astype(np.uint8))

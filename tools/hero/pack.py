# his film for the page: colour on top, the cut-out below at half size, groups of twelve
import sys,cv2,numpy as np,time; sys.path.insert(0,'/home/claude/work/film'); sys.path.insert(0,'/home/claude/work/hero2')
import enc; from seq import S
W='/home/claude/work/'; crf=float(sys.argv[1]); src=sys.argv[2]
def frames():
    for k,(a,b,s) in enumerate(S):
        if src=='old':
            i=120 if a=='S' else (a if s<.5 or b=='S' and s<.5 else (120 if b=='S' else b)); c=cv2.imread(W+f'hero_o/c{i:03d}.png')[...,::-1]; m=cv2.imread(W+f'hero_o/a{i:03d}.png',0)
        else: c=cv2.imread(W+f'hero2/out/c{k:03d}.png')[...,::-1]; m=cv2.imread(W+f'hero2/out/a{k:03d}.png',0)
        f=np.zeros((1620,1920,3),'uint8'); f[:1080]=c; f[1080:,:960]=cv2.resize(m,(960,540),interpolation=cv2.INTER_AREA)[...,None]; yield f
t=time.time(); d,_=enc.x264(frames(),1920,1620,crf,'/tmp/him.h264'); n=len(S); enc.pack('him',list(range(n)),d,None,dict(n=n,w=1920,h=1620,g=enc.GOP),W+'assets/r_him.bin'); print(n,round(len(d)/1e6,2),'MB',round(len(d)/n/1e3,1),'KB a frame',round(time.time()-t),'s')

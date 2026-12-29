import re,numpy as np,cv2,random
from PIL import Image,ImageDraw,ImageFont
s=open('/home/claude/vera/v1/src/print.js').read(); T=dict(re.findall(r'(\w+):`([^`]+)`',s)); W=[re.sub(r'\s+',' ',t).strip() for t in T.values()]; print(list(T),sum(map(len,W)))
F=lambda n,z:ImageFont.truetype('/home/claude/film/tex/%s.ttf'%n,z)
def printed(out,N=4096,cm=16.,cols=2,lead=.395,size=.335,seed=1,ink=(38,33,30),paper=(255,255,255)):
    """a sheet of set type that tiles; blank gutters, chapter heads, foot notes"""
    rnd=random.Random(seed); k=N/cm; im=Image.new('RGB',(N,N),paper); d=ImageDraw.Draw(im); f=F('old',int(size*k)); fi=F('oldi',int(size*k)); fb=F('oldb',int(size*k)); cw=(cm-1.7*cols)/cols; words=' '.join(W[i%len(W)] for i in rnd.sample(range(len(W)),len(W))).split(); words=words*30; wi=rnd.randrange(500)
    for c in range(cols):
        x0=(.85+c*(cw+1.7))*k; y=.25*k; w=cw*k
        while y<(cm-.45)*k:
            if rnd.random()<.045:
                y+=.18*k; h=' '.join(words[wi:wi+3]).strip('.,;').title(); tw=d.textlength(h,font=fb); d.text((x0+(w-tw)/2,y),h,font=fb,fill=ink); y+=lead*k*1.35; wi+=3; continue
            line=[]; ind=.45*k if rnd.random()<.09 else 0; tot=ind
            while True:
                a=words[wi%len(words)]; l=d.textlength(a+' ',font=f)
                if tot+l>w: break
                line.append(a); tot+=l; wi+=1
            ww=[d.textlength(a,font=f) for a in line]; gap=(w-ind-sum(ww))/max(1,len(line)-1); x=x0+ind
            for a,l in zip(line,ww): d.text((x,y),a,font=fi if rnd.random()<.02 else f,fill=ink); x+=l+gap
            y+=lead*k
    a=np.asarray(im).astype(np.float32)/255; n=cv2.resize(np.random.default_rng(seed).random((N//5,N//5)).astype(np.float32),(N,N),interpolation=cv2.INTER_CUBIC); a=1-(1-a)*np.clip(.62+.55*n[...,None],0,1); a=cv2.GaussianBlur(a,(0,0),.7); cv2.imwrite(out,(np.clip(a,0,1)[...,::-1]*255).astype(np.uint8))
printed('tex/print.png')
# stamping for the back of the lowest book: the sign and the name, two rules at each end
L=cv2.imread('/home/claude/vera/assets/img/logo-dark.webp',-1)[...,3].astype(np.float32)/255; WW,HH=4096,760; S=np.zeros((HH,WW),np.float32)
txt=L[:,150:]; z=5.2; t=cv2.resize(txt,None,fx=z,fy=z,interpolation=cv2.INTER_CUBIC); t=np.clip((cv2.GaussianBlur(t,(0,0),2.2)-.5)*9+.5,0,1); ys,xs=np.where(t>.5); t=t[ys.min()-8:ys.max()+8,xs.min()-8:xs.max()+8]; h,w=t.shape; print('name',w,h)
R=int(h*.46); tot=2*R+int(h*.42)+w; x0=(WW-tot)//2; cy=HH//2; big=8; m=np.zeros((HH,WW),np.uint8); cv2.circle(m,((x0+R)*16,cy*16),R*16,255,int(R*.17),cv2.LINE_AA,4); S=np.maximum(S,m/255.); S[cy-h//2:cy-h//2+h,x0+2*R+int(h*.42):x0+2*R+int(h*.42)+w]=np.maximum(S[cy-h//2:cy-h//2+h,x0+2*R+int(h*.42):x0+2*R+int(h*.42)+w],t)
for x,ww in ((250,16),(284,6),(WW-250,16),(WW-284,6)): m[:]=0; cv2.line(m,(x,0),(x,HH),255,ww,cv2.LINE_AA); S=np.maximum(S,m/255.)
im=Image.fromarray((S*255).astype(np.uint8)); d=ImageDraw.Draw(im); f=F('old',190)
for x,a in ((520,'I'),(WW-520,'I')): l=d.textlength(a,font=f); d.text((x-l/2,cy-125),a,font=f,fill=255)
S=np.asarray(im).astype(np.float32)/255; cv2.imwrite('tex/stamp.png',(cv2.GaussianBlur(S,(0,0),1.)*255).astype(np.uint8)); cv2.imwrite('look/t.jpg',np.vstack([cv2.resize((S*255).astype(np.uint8),(1024,190)),cv2.cvtColor(cv2.imread('tex/print.png')[:700,:1024],cv2.COLOR_BGR2GRAY)]))

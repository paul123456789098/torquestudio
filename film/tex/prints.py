# the backs of sixty-four books that do not exist, and a wall that is being painted blue
import numpy as np, cv2, math
from PIL import Image, ImageDraw, ImageFont
O='/home/claude/og/film/scans3/'; G='/usr/share/fonts/truetype/google-fonts/'; I='/usr/share/fonts/opentype/inter/'
F=[G+'ofl/anton/Anton-Regular.ttf',G+'ofl/archivoblack/ArchivoBlack-Regular.ttf',I+'InterDisplay-Bold.otf',I+'Inter-Medium.otf',G+'ofl/cardo/Cardo-Bold.ttf',G+'ofl/crimsontext/CrimsonText-SemiBold.ttf',G+'ofl/crimsontext/CrimsonText-Italic.ttf',G+'Poppins-Medium.ttf',G+'Lora-Variable.ttf',I+'InterDisplay-Light.otf']
T='The Long Wall|Sand and Lime|North Light|A Room for Rain|Casa Baja|Quiet Loads|Shadow Tables|Kitchens|How Water Thinks|Stairs|Lintel|Noon|The Weight of Doors|Patio|Eleven Windows|Dust|Letters to a Mason|On Corners|Slow Houses|Salt|The Unbuilt|Courtyards|Tolerance|A Dry Summer|Formwork|Grey|The Other Side|Balcony|Three Floors Up|Thresholds|What Stays|Curing|House in August|Plaster|Notes on Heat|The Neighbours|Sill|Open Hours|Half a Roof|Ground|Echo|Rooms Without Names|Handrails|Mortar|West|An Hour of Sun|Common Walls|Ceilings|The Garden Plan|Gravity|Low Tide|Bread and Stone|Seventh Drawing|Night Bus|Oranges|Span|Fold|The Shutter|Weather Book|Long Division|A Chair|Pour|Seams|Almost Home'.split('|')
A='Vidal|Okonjo|Marsh|Ferrer|Lindqvist|Arana|Tamm|Osei|Brandt|Quill|Navarro|Ito|Moreau|Sala|Hale|Petrov|Costa|Wren|Adler|Rius'.split('|')
def spines(W=1024,h=112,n=64):
    r=np.random.default_rng(12); im=np.zeros((h*n,W,3),np.uint8); pm=W/360.
    for i in range(n):
        a=Image.new('L',(W,h),0); b=Image.new('L',(W,h),0); d=ImageDraw.Draw(a); e=ImageDraw.Draw(b); f=F[int(r.integers(len(F)))]; s=T[i]; s=s.upper() if f in F[:2] or r.random()<.35 else s; px=int(r.uniform(9.,13.5)*pm*1.18); ft=ImageFont.truetype(f,px); fs=ImageFont.truetype(F[int(r.choice([3,5,7]))],int(r.uniform(6.,7.6)*pm*1.15)); L0,L1=int(W*.5-100*pm),int(W*.5+100*pm); k=r.integers(0,5); w=d.textlength(s,ft)
        while w>150*pm: px=int(px*.92); ft=ImageFont.truetype(f,px); w=d.textlength(s,ft)
        x=L0+int(r.uniform(6,16)*pm) if k in(0,1,3) else int(W/2-w/2); cy=h//2; d.text((x,cy),s,255,ft,anchor='lm'); au=A[int(r.integers(len(A)))]; 
        if x+w+14*pm+d.textlength(au,fs)<L1-6*pm: d.text((L1-6*pm if k!=2 else x+w+10*pm,cy),au,235,fs,anchor='rm' if k!=2 else 'lm')
        if k==1: e.rectangle((L0-W,0,L0+int(3*pm),h),fill=255); e.rectangle((L1+int(1*pm),0,W,h),fill=255)
        if k==3:
            for q in (L0,L0+int(3*pm),L1,L1-int(3*pm)): d.rectangle((q,0,q+max(1,int(.8*pm)),h),fill=220)
        if k==4: e.rectangle((x-int(6*pm),0,x+int(w)+int(6*pm),h),fill=235)
        if r.random()<.4: q=L1+int(9*pm); d.ellipse((q-int(3*pm),cy-int(3*pm),q+int(3*pm),cy+int(3*pm)),outline=220,width=max(1,int(pm*.7)))
        # rubbed print
        nz=cv2.resize(r.random((h//3,W//3)).astype(np.float32),(W,h),interpolation=cv2.INTER_CUBIC); nz=np.clip((nz+.02)/.16,0,1); im[i*h:(i+1)*h,:,0]=(np.asarray(a)*nz).astype(np.uint8); im[i*h:(i+1)*h,:,1]=(np.asarray(b)*np.clip(nz+.4,0,1)).astype(np.uint8)
    Image.fromarray(im[::-1].copy().reshape(im.shape)[::1] if 0 else im).save(O+'spines.png'); return im
def noise(h,w,sy,sx,seed): r=np.random.default_rng(seed); a=r.normal(size=(int(h/sy)+4,int(w/sx)+4)).astype(np.float32); a=cv2.resize(a,(int((int(w/sx)+4)*sx),int((int(h/sy)+4)*sy)),interpolation=cv2.INTER_CUBIC)[:h,:w]; return (a-a.mean())/a.std()
ss=lambda a,b,x: (lambda t: t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def blue(W=4.00,H=3.60,S=2.4e-3,seed=4):
    """x from -3.70 to .30, z from 0 to 3.6, as the plane lies. the outline is the one of version 3, in strokes of a roller"""
    w,h=int(W/S),int(H/S); X=(np.arange(w)+.5)*S-3.70; Z=H-(np.arange(h)+.5)*S; X,Z=np.meshgrid(X,Z); r=np.random.default_rng(seed); cov=np.zeros((h,w),np.float32); th=np.zeros((h,w),np.float32); w0,w1,t=-3.55,-.15,3.35; fib=noise(h,w,34,1.6,1)*.55+noise(h,w,9,2.2,2)*.45; pit=noise(h,w,2.6,2.6,3)*.55+noise(h,w,7,7,5)*.6; n=0
    for p in range(3):
        x=w0+r.uniform(-.02,.10)*(p>0); 
        while x<w1-.19:
            c=x+.115; u=(c-w0)/(w1-w0); top=t-.03-.10*r.random()-(.55 if u>.62 else 0)*(1 if u<.93 else .4); top-= (.0,.10,.22)[p]*r.random(); wob=.006*np.sin(Z*2.1+n)+.004*np.sin(Z*5.3+n*2); L=x+wob; R=x+.232+wob; dry=r.uniform(.10,.30); bot=-.1 if p<2 or r.random()<.6 else r.uniform(.1,.9)
            side=ss(-.004,.004,X-L+.0022*pit)*ss(-.004,.004,R-X+.0022*pit); load=np.clip((top-Z)/dry,0,1); f=.62*fib+.75*pit; run=ss(-.35,.35,(load*3.6-1.75)-f*.75); run=run*(Z<top+.004*fib); 
            if bot>0: run*=ss(-.3,.3,np.clip((Z-bot)/.2,-1,1)*3-1.2-f*.7)
            m=side*run*(1. if p<2 else .96); edge=np.exp(-((X-L-.006)/.0045)**2)+np.exp(-((R-X-.006)/.0045)**2); th=th*(1-m)+m*np.clip(.50+.07*fib*.5+.05*pit*.4+.22*edge*np.clip(load*2,0,1)+.12*(p>0)+.10*(load-.5),0,1); cov=np.maximum(cov,m); x+=.232-r.uniform(.012,.045); n+=1
    # the last stroke on the right, the roller almost empty, and a few drops
    for c,top,k in ((-.115,2.42,.55),(-.02-.06,1.45,.35)):
        m=ss(-.004,.004,X-(c-.10)+.003*pit)*ss(-.004,.004,(c+.10)-X+.003*pit)*ss(-.35,.35,k*1.6-1.0-(.7*fib+.7*pit)*.8+1.2*np.clip((top-Z)/2.2,-1,1)*(Z<top)); m*=(Z<top)*(Z>.05); th=np.where(m>cov,.30,th); cov=np.maximum(cov,m*.95)
    for i in range(46): x,z,q=r.uniform(-3.6,.0),r.uniform(.02,3.4)**1.0,r.uniform(.0018,.0065); m=ss(q+.002,q-.001,np.hypot(X-x,(Z-z)*r.uniform(.7,1.)))*(r.random()<.75); th=np.where(m>cov,.6,th); cov=np.maximum(cov,m)
    cov=cv2.GaussianBlur(cov,(0,0),.6); im=np.zeros((h,w,3),np.uint8); im[...,0]=np.clip(cov*255,0,255); im[...,1]=np.clip(th*255,0,255); Image.fromarray(im).save(O+'bluewall2.png'); return cov,th
if __name__=='__main__':
    im=spines(); c,t=blue(); a=np.concatenate([im[:112*14]],0); cv2.imwrite('/tmp/sp.png',a[...,0]//1*1); q=np.stack([c*(.55+.5*t)*255+ (1-c)*190,c*90*(.6+.5*t)+(1-c)*190,c*20+(1-c)*190],-1).clip(0,255).astype(np.uint8); cv2.imwrite('/tmp/bl.png',cv2.resize(q,None,fx=.6,fy=.6,interpolation=cv2.INTER_AREA)); print(im.shape,c.shape)

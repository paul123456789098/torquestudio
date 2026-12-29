# the morning page, in plain words and large print
from PIL import Image,ImageDraw,ImageFont
import math
W,H=2480,3508; mm=W/210; im=Image.new('RGB',(W,H),(252,251,248)); d=ImageDraw.Draw(im); D={'C':'/home/claude/work/film/SGC.ttf','5':'/home/claude/work/bl/SG500.ttf','6':'/home/claude/work/bl/SG600.ttf','X':'/home/claude/work/bl/SGX.ttf'}; F=lambda f,s: ImageFont.truetype(D[f],round(s*mm)); ink=(14,14,16); gr=(84,84,88); org=(228,62,16)
def T(x,y,t,f,c=ink,a='ls',tr=0.):
    if not tr: d.text((x*mm,y*mm),t,font=f,fill=c,anchor=a); return
    X=x*mm
    for i,ch in enumerate(t): d.text((X,y*mm),ch,font=f,fill=c,anchor='ls'); X+=f.getlength(t[i:i+2])-(f.getlength(t[i+1:i+2]) if i+1<len(t) else 0)+tr*mm
T(16,25,'Sonde',F('C',11)); T(194,25,'Tuesday, 17 November',F('5',7.),gr,'rs')
T(15,57,'Checkout was slow',F('C',25.5),tr=-.55); T(15,81,'for 44 seconds.',F('C',25.5),tr=-.55)
x0,x1,lo,hi=16,194,133,105; a,b=62,140; P=[]
ez=lambda t:t*t*(3-2*t)
for i in range(1201):
    x=x0+(x1-x0)*i/1200; v=0 if x<a or x>b+13 else ez((x-a)/16) if x<a+16 else 1 if x<b else 1-ez((x-b)/13); P.append((x*mm,(lo-(lo-hi)*v)*mm))
def run(p,c):
    for q in p[::3]: d.ellipse([q[0]-1.0*mm,q[1]-1.0*mm,q[0]+1.0*mm,q[1]+1.0*mm],fill=c)
def dense(p):
    o=[]
    for u,v in zip(p,p[1:]):
        n=max(1,int(math.hypot(v[0]-u[0],v[1]-u[1])/1.2)); o+=[(u[0]+(v[0]-u[0])*k/n,u[1]+(v[1]-u[1])*k/n) for k in range(n)]
    return o
run(dense([p for p in P if p[0]<=a*mm]),ink); run(dense([p for p in P if a*mm<=p[0]<=(b+13)*mm]),org); run(dense([p for p in P if p[0]>=(b+13)*mm]),ink)
T((a+16+b)/2,hi-4.5,'4.2 s',F('C',12.5),org,'ms'); T(x0,lo-5,'0.2 s',F('C',9.5)); T(x1,lo-5,'0.2 s',F('C',9.5),ink,'rs'); T(a,lo+10,'3:14:08',F('6',7.),ink,'ms'); T(b+13,lo+10,'3:14:52',F('6',7.),ink,'ms')
y=160
for t,l in(('3:14:08',['Checkout slows down from','0.2 to 4.2 seconds.']),('3:14:21',['The ledger database is','the one waiting.']),('3:14:30',['Deploy #4127 had cut its','connections from 40 to 4.']),('3:14:40',['Sonde rolls the deploy back.']),('3:14:52',['Checkout is fast again.'])):
    T(16,y,t,F('6',9.2),org if t=='3:14:30' else ink)
    for k,s in enumerate(l): T(60,y+k*11,s,F('5',9.2))
    y+=11*len(l)+4.4
T(16,279.5,'Nobody was woken up.',F('C',14.5)); im.save('/home/claude/work/film/tex/report.png'); im.resize((744,1052),Image.LANCZOS).save('/tmp/st/report.png'); print('last line',y)

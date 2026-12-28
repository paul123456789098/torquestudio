from PIL import Image,ImageDraw,ImageFont
import random
W,H=2480,3508; mm=W/210; im=Image.new('RGB',(W,H),(250,248,243)); d=ImageDraw.Draw(im); F=lambda f,s: ImageFont.truetype(f'/home/claude/work/bl/{f}.ttf',round(s*mm)); ink=(24,25,28); gr=(108,108,110); org=(226,66,18)
def T(x,y,t,f,c=ink,a='ls'): d.text((x*mm,y*mm),t,font=f,fill=c,anchor=a)
T(16,24,'Sonde',F('SG600',9)); T(194,24,'Tuesday 17 November, 07:30',F('SG400',4.6),gr,'rs'); T(15,52,'Incident #218',F('SGX',14.5)); T(16,62.5,'checkout-api, 44 seconds, closed',F('SG500',6),gr)
x0,x1,y0,y1=16,194,76,120
for lab,yy in (('4 s',y0+4),('2 s',(y0+y1)/2+2)): d.line([(x0*mm,yy*mm),(x1*mm,yy*mm)],fill=(222,218,209),width=round(.25*mm)); T(x1,yy-1.2,lab,F('SG400',3.8),gr,'rs')
r=random.Random(5); P=[]
for i in range(361):
    t=i/360; s=t*150-40; v=.18+r.random()*.03
    if 0<=s<44: v=.18+(4.2-.18)*min(1,s/2.2)*(1 if s<33 else max(0,1-(s-33)/8))+(r.random()-.5)*(.5 if 2<s<33 else .05)
    P.append(((x0+(x1-x0)*t)*mm,(y1-(y1-y0-4)*min(v,4.45)/4.4)*mm))
a=(x0+(x1-x0)*40/150)*mm; b=(x0+(x1-x0)*84/150)*mm; d.rectangle([a,(y0-1)*mm,b,y1*mm],fill=(253,226,212)); d.line(P,fill=org,width=round(.9*mm),joint='curve'); d.line([(x0*mm,y1*mm),(x1*mm,y1*mm)],fill=ink,width=round(.35*mm)); T(a/mm,127,'03:14:08',F('SG500',4.4)); T(b/mm,127,'03:14:51',F('SG500',4.4))
y=145
for t,l in (('03:14:08',['p99 latency on checkout-api','crosses 800 ms.']),('03:14:09',['Incident opened. The page is held.']),('03:14:21',['Slow traces meet at ledger-db,','waiting for connections.']),('03:14:30',['Cause found: deploy #4127 set','pool_size from 40 to 4.']),('03:14:40',['Rolled back to deploy #4126','under the night policy.']),('03:14:51',['Latency under objective.','Incident closed.'])):
    T(16,y,t,F('SG600',6.6),org if t=='03:14:30' else ink)
    for k,s in enumerate(l): T(56,y+k*8.4,s,F('SG400',6.6))
    y+=8.4*len(l)+6.4
T(16,281,'Nobody was woken up.',F('SG600',6.6)); im.save('/home/claude/work/film/tex/report.png')

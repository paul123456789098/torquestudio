# Flat artwork for the paper, felt, card and brass things. Python 3 + Pillow.
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
import numpy as np, math, random, os
H=os.path.dirname(os.path.abspath(__file__)); F=lambda n,s: ImageFont.truetype(f'{H}/fonts/{n}.ttf',s); T=H+'/tex/'
INK=(24,34,38); TEAL=(0,48,60); OR=(255,107,26)
def pencil(d,pts,col,w,seed=1):
    r=random.Random(seed); p=[(x+r.gauss(0,.8),y+r.gauss(0,.8)) for x,y in pts]
    for i in range(len(p)-1): d.line([p[i],p[i+1]],fill=col,width=int(w*r.uniform(.8,1.15)+.5)); d.ellipse([p[i][0]-w/2,p[i][1]-w/2,p[i][0]+w/2,p[i][1]+w/2],fill=col)
def form():
    W,Hh=1700,2200; im=Image.new('RGB',(W,Hh),(250,248,243)); d=ImageDraw.Draw(im); L,R=96,W-96; f=lambda s,b=0: F('px700' if b else 'px400',s)
    d.text((L,86),'Form',font=f(24),fill=INK); d.text((L+58,52),'1040',font=f(78,1),fill=INK); d.text((L+250,62),'Department of the Treasury, Internal Revenue Service',font=f(22),fill=INK); d.text((L+250,94),'U.S. Individual Income Tax Return',font=f(40,1),fill=INK); d.text((R-300,56),'2025',font=F('px400',86),fill=INK); d.text((R-72,72),'OMB No.',font=f(16),fill=INK); d.text((R-78,94),'1545-0074',font=f(16),fill=INK); d.line([(L,154),(R,154)],fill=INK,width=4)
    d.text((L,166),'For the year Jan. 1 to Dec. 31, 2025, or other tax year beginning',font=f(19),fill=INK); y=198
    for row in ((('Your first name and middle initial',0,.38),('Last name',.38,.72),('Your social security number',.72,1)),(('If joint return, spouse’s first name and middle initial',0,.38),('Last name',.38,.72),('Spouse’s social security number',.72,1)),(('Home address (number and street). If you have a P.O. box, see instructions.',0,.6),('Apt. no.',.6,.72),('Presidential Election Campaign',.72,1)),(('City, town, or post office. If you have a foreign address, also complete spaces below.',0,.5),('State',.5,.6),('ZIP code',.6,.72),('',.72,1))):
        for t,a,b in row: x0=L+(R-L)*a; d.rectangle([x0,y,L+(R-L)*b,y+66],outline=INK,width=2); d.text((x0+8,y+5),t,font=f(16),fill=INK)
        y+=66
    y+=16; d.text((L,y),'Filing Status',font=f(24,1),fill=INK); x=L+230
    for i,t in enumerate(('Single','Married filing jointly (even if only one had income)','Head of household (HOH)')):
        d.rectangle([x,y+3,x+20,y+23],outline=INK,width=2)
        if i==1: d.line([(x+4,y+13),(x+9,y+19),(x+18,y+4)],fill=INK,width=4)
        d.text((x+30,y+2),t,font=f(20),fill=INK); x+=60+d.textlength(t,font=f(20))
    y+=44; d.line([(L,y),(R,y)],fill=INK,width=2); d.text((L,y+10),'Dependents',font=f(24,1),fill=INK); d.text((L+230,y+12),'(1) First name     Last name                    (2) Social security number          (3) Relationship to you            (4) Child tax credit',font=f(18),fill=INK); y+=44
    for i in range(3): d.rectangle([L+230,y,R,y+34],outline=INK,width=1); d.line([(L+650,y),(L+650,y+34)],fill=INK); d.line([(L+930,y),(L+930,y+34)],fill=INK); d.line([(L+1210,y),(L+1210,y+34)],fill=INK); d.rectangle([L+1330,y+8,L+1348,y+26],outline=INK,width=2); y+=34
    y+=14; d.line([(L,y),(R,y)],fill=INK,width=3); d.text((L,y+12),'Income',font=f(28,1),fill=INK)
    for i,t in enumerate(('Attach Form(s)','W-2 here. Also','attach Forms','W-2G and','1099-R if tax','was withheld.')): d.text((L,y+58+i*24),t,font=f(18,1 if i<2 else 0),fill=INK)
    rows=[('1a','Total amount from Form(s) W-2, box 1 (see instructions)','1a','284,300'),('b','Household employee wages not reported on Form(s) W-2','1b',0),('c','Tip income not reported on line 1a (see instructions)','1c',0),('d','Medicaid waiver payments not reported on Form(s) W-2 (see instructions)','1d',0),('e','Taxable dependent care benefits from Form 2441, line 26','1e',0),('f','Employer-provided adoption benefits from Form 8839, line 29','1f',0),('g','Wages from Form 8919, line 6','1g',0),('h','Other earned income (see instructions)','1h',0),('z','Add lines 1a through 1h','1z','284,300'),('2a','Tax-exempt interest','2b','857'),('3a','Qualified dividends','3b','6,233'),('4a','IRA distributions','4b',0),('5a','Pensions and annuities','5b',0),('6a','Social security benefits','6b',0),('7','Capital gain or (loss). Attach Schedule D if required','7','4,478'),('8','Additional income from Schedule 1, line 10','8',0),('9','Add lines 1z, 2b, 3b, 4b, 5b, 6b, 7, and 8. This is your total income','9','295,868'),('10','Adjustments to income from Schedule 1, line 26','10',0),('11','Subtract line 10 from line 9. This is your adjusted gross income','11','295,868'),('12','Standard deduction or itemized deductions (from Schedule A)','12','31,500'),('13','Qualified business income deduction from Form 8995 or Form 8995-A','13',0),('14','Add lines 12 and 13','14','31,500'),('15','Subtract line 14 from line 11. If zero or less, enter -0-. This is your taxable income','15','264,368'),('16','Tax (see instructions). Check if any from Form(s): 1  8814   2  4972','16','49,142'),('17','Amount from Schedule 2, line 3','17',0),('18','Add lines 16 and 17','18','49,142'),('19','Child tax credit or credit for other dependents from Schedule 8812','19','2,200'),('20','Amount from Schedule 3, line 8','20',0),('21','Add lines 19 and 20','21','2,200'),('22','Subtract line 21 from line 18. If zero or less, enter -0-','22','46,942'),('23','Other taxes, including self-employment tax, from Schedule 2, line 21','23',0),('24','Add lines 22 and 23. This is your total tax','24','46,942')]
    y0=y; r=random.Random(3); y+=8; hot=None
    for a,t,n,v in rows:
        b=1 if 'This is your' in t else 0; d.text((L+204-d.textlength(a,font=f(20,1))/2,y+7),a,font=f(20,1),fill=INK); d.text((L+232,y+7),t,font=f(20,b),fill=INK); x=L+240+d.textlength(t,font=f(20,b))
        while x<R-268: d.text((x+8,y+7),'.',font=f(20),fill=INK); x+=26
        d.rectangle([R-250,y,R-196,y+37],outline=INK,width=2,fill=(236,234,228)); d.text((R-223-d.textlength(n,font=f(18,1))/2,y+8),n,font=f(18,1),fill=INK); d.line([(R-196,y+37),(R,y+37)],fill=INK,width=2); d.line([(R,y),(R,y+37)],fill=INK,width=2)
        if v: s=v; d.text((R-14-d.textlength(s,font=F('px500',25)),y+4),s,font=F('px500',25),fill=(20,42,66))
        if n=='15': hot=(R-120,y+18)
        y+=37
    d.line([(L+176,y0),(L+176,y)],fill=INK,width=2); y+=22; d.line([(L,y),(R,y)],fill=INK,width=3); d.text((L,y+12),'Sign',font=f(30,1),fill=INK); d.text((L,y+46),'Here',font=f(30,1),fill=INK); d.text((L+160,y+10),'Under penalties of perjury, I declare that I have examined this return and accompanying schedules and statements, and to the best of my',font=f(17),fill=INK); d.text((L+160,y+32),'knowledge and belief, they are true, correct, and complete.',font=f(17),fill=INK)
    for a,b,t in ((160,760,'Your signature'),(780,960,'Date'),(980,1508,'Your occupation')): d.rectangle([L+a,y+64,L+b,y+136],outline=INK,width=2); d.text((L+a+8,y+68),t,font=f(15),fill=INK)
    d.text((L,Hh-70),'For Disclosure, Privacy Act, and Paperwork Reduction Act Notice, see separate instructions.',font=f(17),fill=INK); d.text((R-190,Hh-74),'Form 1040 (2025)',font=f(20,1),fill=INK)
    sg=[(L+190+i*5.2,y+112-22*math.sin(i*.42)*math.exp(-i*.012)-9*math.sin(i*1.31)) for i in range(92)]; pencil(d,sg,(28,44,92),4,5) # a signature
    pl=Image.new('RGBA',(W,Hh),(0,0,0,0)); q=ImageDraw.Draw(pl); a=np.linspace(.4,2*math.pi+.9,70); pencil(q,[(hot[0]+math.cos(t)*(134+t*2),hot[1]+math.sin(t)*(33+t)) for t in a],(236,88,16,225),7,2); im.paste(pl,(0,0),pl)
    st=Image.new('L',(620,250),0); q=ImageDraw.Draw(st); q.rounded_rectangle([12,12,608,238],22,outline=255,width=11); q.text((310,24),'FILED',font=F('px700',128),fill=255,anchor='ma'); q.text((310,166),'APR 2 2026',font=F('px700',50),fill=255,anchor='ma'); n=np.asarray(st).astype(float); rg=np.random.default_rng(2); w=rg.random((63,155)); w=np.asarray(Image.fromarray((w*255).astype('uint8')).resize((620,248+2),Image.BICUBIC)).astype(float)/255; g=rg.random((250,620)); n*=np.clip(1.25-w*.75,0,1)*(g>.06); st=Image.fromarray(n.clip(0,255).astype('uint8')).filter(ImageFilter.GaussianBlur(.8)).rotate(9,expand=True,resample=Image.BICUBIC); im.paste(Image.new('RGB',st.size,(0,86,104)),(620,268),Image.eval(st,lambda v:int(v*.86))); im.save(T+'form.png')
def badge():
    W,Hh=856,1360; im=Image.new('RGB',(W,Hh),(250,249,245)); d=ImageDraw.Draw(im); d.rectangle([0,0,W,430],fill=TEAL); d.text((64,196),'Vesting',font=F('ivy300',150),fill=(248,246,242)); d.text((W-64,120),'RSUs',font=F('px600',44),fill=(248,246,242),anchor='ra')
    for i,(y,v,w,c) in enumerate((('2024','$210K',.95,(45,165,217)),('2025','$148K',.66,(255,107,26)),('2026','$92K',.41,(0,113,59)))): Y=520+i*236; d.text((64,Y),y,font=F('px600',52),fill=TEAL); d.text((W-64,Y),v,font=F('px600',52),fill=TEAL,anchor='ra'); d.rounded_rectangle([64,Y+84,W-64,Y+132],24,fill=(228,229,225)); d.rounded_rectangle([64,Y+84,64+(W-128)*w,Y+132],24,fill=c)
    im.save(T+'badge.png')
def pennant():
    W,Hh=2048,768; a=Image.new('L',(W,Hh),0); q=ImageDraw.Draw(a); t='CLASS OF 2044'; x=170
    for i,ch in enumerate(t): # letters shrink toward the point
        k=1-(x-170)/1950; s=int(330*k+34); f=F('px700',s); q.text((x,Hh/2),ch,font=f,fill=255,anchor='lm'); x+=q.textlength(ch,font=f)*1.03+(4 if ch!=' ' else -18*k)
    a.save(T+'pennant.png'); print('pennant end',x)
def will():
    W,Hh=1600,1100; im=Image.new('L',(W,Hh),255); d=ImageDraw.Draw(im); d.text((W*.285,955),'Last Will',font=F('ivyi',112),fill=0,anchor='mm'); d.text((W*.715,955),'& Testament',font=F('ivyi',112),fill=0,anchor='mm'); im.save(T+'will.png')
    n=Image.new('L',(1024,1024),0); import json; lg=json.load(open(H+'/logo.json')); q=ImageDraw.Draw(n); k=15.2; [q.polygon([(512+x*k,512-y*k) for x,y in lg[c]],fill=255) for c in 'DT']; n=n.filter(ImageFilter.GaussianBlur(9)); n.save(T+'mark.png')
def plate():
    W,Hh=2048,512; im=Image.new('L',(W,Hh),0); d=ImageDraw.Draw(im); d.text((W/2,214),'Adrianna Adams',font=F('ivy400',222),fill=255,anchor='mm'); d.text((W/2,398),'CERTIFIED FINANCIAL PLANNER®',font=F('px600',64),fill=255,anchor='mm',features=None); im.save(T+'plate.png')
if __name__=='__main__':
    os.makedirs(T,exist_ok=True); form(); badge(); pennant(); will(); plate()

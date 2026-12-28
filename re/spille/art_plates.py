# eight printed glasses, 60 x 44 cm: flat screen-print shapes, black key line, transparent colour
from artlib import *
import sys,os
W,H=60.,44.; K=.42
def P(d,f,sw=0,sc=BLK,extra=''): return f'<path d="{d}" fill="{f}"'+(f' stroke="{sc}" stroke-width="{n(sw)}" stroke-linejoin="round" stroke-linecap="round"' if sw else '')+f' {extra}/>'
def L(d,c,w,extra=''): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{n(w)}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def el(cx,cy,rx,ry,f,extra=''): return f'<ellipse cx="{n(cx)}" cy="{n(cy)}" rx="{n(rx)}" ry="{n(ry)}" fill="{f}" {extra}/>'
def pg(p,f,sw=0,sc=BLK): return P('M'+'L'.join(f'{n(a)} {n(b)}' for a,b in p)+'Z',f,sw,sc)
def rays(cx,cy,R,k,f,off=0,w=.5): return ''.join(poly([(cx,cy),pt(cx,cy,R,off+i*360/k),pt(cx,cy,R,off+(i+w)*360/k)],f) for i in range(k))
def plate(bg,body): 
    c='<clipPath id="k"><rect x="1.5" y="1.5" width="57" height="41" rx="2.6"/></clipPath>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="1800" height="1320" viewBox="0 0 60 44"><defs>{c}</defs><g clip-path="url(#k)">{rect(0,0,W,H,0,bg)}{body}</g><rect x="1.72" y="1.72" width="56.56" height="40.56" rx="2.4" fill="none" stroke="{BLK}" stroke-width=".46"/></svg>'
def title(s,y,cap,fill,x=30,track=.0,sh=BLK,off=.42,al='c',sx=1.0): return text(s,x+off,y+off,cap,sh,track=track,al=al,sx=sx)+text(s,x,y,cap,fill,track=track,al=al,sx=sx)
def fit(s,w,track=0): return w/textw(s,1,track=track)
def thor():
    s=rays(30,17,70,24,'#0c3aa6',4,.5)
    for a,l,w in ((-62,40,2.6),(-24,38,2.0),(28,38,2.2),(64,42,2.6),(118,40,2.2),(-118,40,2.2)):   # bolts
        p=[]; q=[]; dx,dy=math.sin(math.radians(a)),-math.cos(math.radians(a)); nx,ny=-dy,dx
        for i,(t,o) in enumerate(((8,-.4),(17,1.5),(15.5,-.5),(26,1.2),(24,-.9),(l,.2))): p.append((30+dx*t+nx*o*w*.75,17+dy*t+ny*o*w*.75))
        for (t,o) in reversed(((8,.9),(14.6,2.7),(13.6,.9),(23.4,2.5),(21.8,.5))): q.append((30+dx*t+nx*o*w*.75,17+dy*t+ny*o*w*.75))
        s+=pg(p+q,YEL,K)
    for x,y,r in ((4,36,7),(12,38,6),(20,39.5,5.4),(56,36,7),(48,38,6),(40,39.5,5.4),(30,41,5)): s+=circ(x,y,r+K,BLK)
    for x,y,r in ((4,36,7),(12,38,6),(20,39.5,5.4),(56,36,7),(48,38,6),(40,39.5,5.4),(30,41,5)): s+=circ(x,y,r,'#123f9e')
    # the hammer
    s+=rect(27.7,18,4.6,17.4,1.2,BLK)+rect(28.12,18,3.76,17,.9,ORG)+''.join(P(f'M28.12 {n(20.4+i*2.2)}L31.88 {n(21.9+i*2.2)}L31.88 {n(23.0+i*2.2)}L28.12 {n(21.5+i*2.2)}Z','#a83b00') for i in range(6))
    s+=pg([(13.2,8.2),(16.4,5),(43.6,5),(46.8,8.2),(46.8,17.2),(43.6,20.4),(16.4,20.4),(13.2,17.2)],BLK,1.0)+pg([(13.6,8.4),(16.6,5.4),(43.4,5.4),(46.4,8.4),(46.4,17),(43.4,20),(16.6,20),(13.6,17)],'#a9e4ff')
    s+=pg([(13.6,8.4),(16.6,5.4),(20.2,5.4),(20.2,20),(16.6,20),(13.6,17)],'#5aa9ff')+pg([(46.4,8.4),(43.4,5.4),(39.8,5.4),(39.8,20),(43.4,20),(46.4,17)],'#5aa9ff')
    for r,c in ((5.6,BLK),(5.2,WHT),(4.1,BLK),(3.7,YEL)): s+=circ(30,12.7,r,c)
    s+=star(30,12.7,3.1,1.35,8,BLUE,0)+circ(30,12.7,.8,WHT)
    for x in (22.3,37.7): s+=''.join(circ(x,7.4+i*2.65,.55,BLUE) for i in range(5))
    t='THORS HAMMER'; c=fit(t,53,.02); return plate('#071d66',s+title(t,41.0,c,YEL,track=.02))
def baker():
    s=rays(41,17,70,20,'#0c4d45',0,.5)
    # brick wall and lamp
    for r in range(9):
        for i in range(5): s+=rect(1.5+i*5.2-(r%2)*2.6,2+r*3.5,4.9,3.2,.25,'#0a3b38' if (i+r)%3 else '#11574e')
    s+=rect(10.2,13,1.5,24,.3,BLK)+rect(8,36,6,2.2,.4,BLK)+pg([(7,5.6),(14.9,5.6),(13.4,13.4),(8.5,13.4)],BLK,.8)+pg([(7.5,6.1),(14.4,6.1),(13.1,13),(8.8,13)],YEL)+pg([(9.6,6.1),(12.3,6.1),(11.8,13),(10.1,13)],'#fff0a8')+pg([(6.2,5.7),(15.7,5.7),(11,2.4)],BLK)+circ(11,2.6,.8,BLK)
    # the glass
    s+=group(rect(-1.9,12.4,3.8,16.4,1.5,BLK)+rect(-1.45,12.4,2.9,15.9,1.2,ORG)+rect(-1.45,14.2,2.9,.9,0,'#a83b00')+rect(-1.45,25.4,2.9,.9,0,'#a83b00'),'translate(38 16.6) rotate(-42)')
    s+=circ(38,16.6,13.6,BLK)+circ(38,16.6,13.1,YEL)+circ(38,16.6,11.9,BLK)+circ(38,16.6,11.45,'#d8fff2')
    s+='<clipPath id="g"><circle cx="38" cy="16.6" r="11.45"/></clipPath><g clip-path="url(#g)">'
    for i in range(9): r=1.1+i*1.42; s+=L(f'M{n(38-r*.92)} {n(25.8)}L{n(38-r*.92)} {n(17.2)}A{n(r*.92)} {n(r*1.12)} 0 0 1 {n(38+r*.92)} 17.2L{n(38+r*.92)} {n(23.4+ (i%3)*1.1)}','#0b6d5f',.62)
    s+='</g>'+L('M30.4 12.6A8.8 8.8 0 0 1 34.6 8.5',WHT,1.0)
    t='BAKER'; u='STREET'; s+=title(t,34.0,6.0,WHT,x=4.6,al='l',track=.0)+title(u,41.0,5.2,YEL,x=4.6,al='l',track=.0); return plate('#08332f',s)
def orient():
    s=rect(0,0,60,44,0,'#c91f16')+rays(30,30,70,26,ORG,3,.5)+circ(30,30,19.5,BLK)+circ(30,30,19,YEL)
    for x,y,r in ((21,7.5,4.2),(14.6,5.4,3.4),(26,4.2,3.6),(9,8,2.6)): s+=circ(x,y,r+.42,BLK)
    for x,y,r in ((21,7.5,4.2),(14.6,5.4,3.4),(26,4.2,3.6),(9,8,2.6)): s+=circ(x,y,r,WHT)
    s+=pg([(26.4,8.4),(33.6,8.4),(32.4,14.6),(27.6,14.6)],BLK,.8)+pg([(26.8,8.8),(33.2,8.8),(32.1,14.2),(27.9,14.2)],BLUE)
    s+=rect(17.6,14.4,24.8,19.2,8.8,BLK)+rect(18.1,14.9,23.8,18.2,8.4,BLUE)+circ(30,23.6,8.5,BLK)+circ(30,23.6,8.05,'#0f56d6')+circ(30,23.6,6.2,BLK)+circ(30,23.6,5.8,YEL)+circ(30,23.6,4.4,BLK)+circ(30,23.6,4.05,'#fff3c0')
    s+=star(30,23.6,3.3,1.5,8,RED)
    for i in range(14): p=pt(30,23.6,7.2,i*360/14); s+=circ(p[0],p[1],.42,YEL)
    s+=rect(13.6,32.4,32.8,4.3,.9,BLK)+rect(14.05,32.85,31.9,3.4,.6,RED)+''.join(circ(x,34.55,1.35,BLK)+circ(x,34.55,.95,YEL) for x in (17,43))
    s+=pg([(17,36.6),(43,36.6),(47.4,43),(12.6,43)],BLK)+''.join(pg([(18.4+i*3.3,37),(19.9+i*3.3,37),(18.7+i*4.1-1.4,43),(16.6+i*4.1-1.4,43)],YEL) for i in range(8))
    c=fit('ORIENT',15.0,.0); s+=''; 
    s+=rect(1.5,36.0,57,6.5,0,BLK)+text('ORIENT EXPRESSEN',30,41.2,fit('ORIENT EXPRESSEN',52,.03),YEL,track=.03); return plate('#c91f16',s)
def kattegat():
    s=rect(0,0,60,44,0,'#0e8fe0')+rays(44,12,70,22,'#2aa6f2',0,.5)+pg([(15,7.6),(62,-2.2),(62,19.4),(15,8.9)],'#ffe98a')+circ(44,12.5,7.2,BLK)+circ(44,12.5,6.8,YEL)
    # lighthouse
    s+=pg([(9.6,31),(18.4,31),(16.6,11.6),(11.4,11.6)],BLK,.9)
    for i in range(5): y0=12+i*3.9; f=lambda y:(y-11.6)/(31-11.6); a=lambda y:11.4-1.8*f(y); b=lambda y:16.6+1.8*f(y); s+=pg([(a(y0),y0),(b(y0),y0),(b(y0+3.9),y0+3.9),(a(y0+3.9),y0+3.9)],RED if i%2==0 else WHT)
    s+=rect(9.8,10.4,8.4,1.6,.3,BLK)+rect(11.2,5.6,5.6,5,.3,BLK)+rect(11.75,6.1,4.5,4.2,.2,'#fff0a8')+pg([(10.2,5.8),(17.8,5.8),(14,2.6)],BLK)
    # ship
    s+=pg([(27.5,27.6),(49.5,27.6),(46.4,34.5),(31,34.5)],BLK,.9)+pg([(28.2,28),(48.8,28),(46,34),(31.4,34)],ORG)+rect(37.6,9.5,.9,18.2,.2,BLK)
    s+=P('M37.2 11C32.6 15.4 30 20.6 29.4 26.2L37.2 26.2Z',WHT,K)+P('M39 10.4C45.4 14 49 20 49.4 26.2L39 26.2Z',WHT,K)+P('M39 17.4C43.4 17.4 46.6 17.8 48.2 18.4C48.9 20.8 49.2 23 49.2 24L39 22.6Z',RED)
    for r,(c,y) in enumerate((('#1463d8',30.5),('#0a42ab',34.2),('#082f7c',37.9))):
        off=(r%2)*3.4; s+=''.join(circ(-2+off+i*6.8,y+3.6,3.9,BLK) for i in range(11))+''.join(circ(-2+off+i*6.8,y+3.6,3.48,c)+L(f'M{n(-4.1+off+i*6.8)} {n(y+3.5)}A2.1 2.1 0 0 1 {n(.1+off+i*6.8)} {n(y+3.5)}','#7de6fe',.42) for i in range(11))+rect(0,y+4.6,60,5,0,c)
    t='KATTEGAT'; return plate('#0e8fe0',s+title(t,41.4,fit(t,46,.03),WHT,track=.03))
def flamingo():
    s=rect(0,0,60,44,0,'#00a98a')+rays(30,44,70,30,'#00c4a0',0,.5)
    def bird(x,y,k,flip=1):
        b=L('M2 24L2 34M6 24L6 31L2.4 31',BLK,1.5)+L('M2 24L2 34M6 24L6 31L2.4 31','#ff4f7b',.72)
        b+=P('M-6 -2C-8.6 -8 -3.4 -13.4 1.4 -10.2C4.6 -8 3.8 -3.4 .4 -.4C-3.6 3 -8 7 -7.4 13.6C-7 20.6 0 25.2 7 24.4C13.8 23.6 18 18 20.4 11.4C14.4 14.2 9.4 10.6 4.2 11C-1 11.4 -3.4 9.2 -1.6 6C.6 2.6 6.8 -1.4 6.6 -7.4C6.4 -13.6 .8 -16.8 -4.4 -15.4C-10.4 -13.8 -12.2 -7.4 -10.2 -2.6Z','#ff6f98',.95)
        b+=P('M5.8 14C10 12.6 14.4 15 18 13.6C15.6 18.8 11 21.4 6.4 20.6C2.4 20 1.6 15.6 5.8 14Z','#ff3d72')+P('M-10.4 -3.2C-13.2 -2.8 -14.2 -.4 -13.4 2.6C-11.6 2 -8.4 .2 -6 -2.2Z',WHT,.6)+P('M-13.5 .2C-13.9 1.2 -13.7 2.2 -13.4 2.8C-12.4 2.6 -10.9 1.9 -9.6 1.1Z',BLK)+circ(-5.6,-9.6,1.15,WHT)+circ(-5.8,-9.6,.62,BLK); return group(b,f'translate({x} {y}) scale({k*flip} {k})')
    s+=bird(17.6,17.6,.86)+bird(43,20.4,.74,-1)
    for x,y,r,c,t in ((30,9.4,5.2,YEL,'7'),(38.6,6.6,3.3,RED,'25'),(21.8,5.0,2.7,SKY,'50'),(30.4,21.8,3.9,VIO,'11')): s+=circ(x,y,r+.42,BLK)+circ(x,y,r,c)+circ(x,y,r*.62,WHT)+text(t,x,y+r*.33,r*(.68 if len(t)<2 else .54),BLK,track=-.02)
    s+=rect(0,33.2,60,11,0,BLK)+text('BINGO FLAMINGO',30,40.8,fit('BINGO FLAMINGO',52,.02),'#ff8fb8',track=.02); return plate('#00a98a',s)
def everest():
    s=rect(0,0,60,44,0,'#5b2bd1')+rays(30,33,70,28,'#6d3be6',2,.5)+circ(41.5,11.5,6.8,BLK)+circ(41.5,11.5,6.4,ORG)
    def m(p,snow,c1,c2,a,z):
        return pg(p,BLK,1.0)+pg(p,c1)+pg([a,p[2],z],c2)+pg(snow,WHT)
    s+=m([(-4,37),(14,13.6),(31,37)],[(14,13.6),(8.8,20.4),(11.6,19.2),(13.6,22),(16,19.4),(18.8,20.2)],'#1f7fe0','#0a42ab',(14,13.6),(17,37))+m([(33,37),(49,16.4),(64,37)],[(49,16.4),(44.4,22.4),(47,21.4),(49.2,24),(51.4,21.8),(53.4,22.4)],'#1f7fe0','#0a42ab',(49,16.4),(52,37))
    s+=m([(8,39),(30.5,5.4),(54,39)],[(30.5,5.4),(21.6,18.7),(25.4,16.8),(28.6,21.8),(32,17.4),(35.4,20.6),(39.9,18.9)],'#46c4ff','#0f62d6',(30.5,5.4),(34.6,39))
    s+=rect(30.05,1.9,.8,4,.1,BLK)+rect(30.85,2.1,5.4,3.2,0,RED)+rect(32.2,2.1,.75,3.2,0,WHT)+rect(30.85,3.3,5.4,.75,0,WHT)
    s+=rect(0,33.4,60,11,0,BLK)+text('MOUNT EVEREST',30,40.8,fit('MOUNT EVEREST',52,.02),SKY,track=.02); return plate('#5b2bd1',s)
def robots():
    s=rect(0,0,60,44,0,ORG)+''.join(circ(x*4.2+(y%2)*2.1,y*3.7,1.05,'#ff9a3d') for x in range(16) for y in range(13))
    s+=rect(29,1.5,2,5,0,BLK)+circ(30,3.4,2.0,BLK)+circ(30,3.4,1.55,RED)
    s+=rect(10.4,14.4,7,10.6,1.8,BLK)+rect(42.6,14.4,7,10.6,1.8,BLK)+rect(11,15,5.8,9.4,1.4,RED)+rect(43.2,15,5.8,9.4,1.4,RED)
    s+=rect(14.6,6,30.8,28.4,5,BLK)+rect(15.2,6.6,29.6,27.2,4.5,'#3fc6ff')+rect(15.2,24.8,29.6,9,4.5,'#0f86e0')+rect(15.2,22,29.6,6,0,'#3fc6ff')
    for x in (23,37): s+=circ(x,15.4,5.3,BLK)+circ(x,15.4,4.8,WHT)+circ(x,15.4,3.1,BLK)+circ(x,15.4,2.7,YEL)+circ(x,15.4,1.3,BLK)+circ(x-1.5,13.8,.8,WHT)
    s+=rect(20.4,24.6,19.2,6.6,1.6,BLK)+''.join(rect(21.0+i*3.05,25.2,2.6,5.4,.5,(YEL,WHT)[i%2]) for i in range(6))
    for x,y in ((17.6,9),(42.4,9),(17.6,31.4),(42.4,31.4)): s+=circ(x,y,.95,BLK)+L(f'M{n(x-.4)} {n(y-.4)}L{n(x+.4)} {n(y+.4)}','#3fc6ff',.24)
    for x,f in ((4.6,-1),(55.4,1)): s+=L(f'M{x} 9q{2.6*f} 2.4 0 4.8t0 4.8t0 4.8t0 4.8',BLK,1.7)+L(f'M{x} 9q{2.6*f} 2.4 0 4.8t0 4.8t0 4.8t0 4.8',YEL,.86)
    s+=rect(0,35.2,60,10,0,BLK)+text('ROBOTS',30,41.6,5.1,YEL,track=.16); return plate(ORG,s)
def hummer():
    s=rect(0,0,60,44,0,'#ffb900')+rays(30,18,70,32,'#ffd04a',0,.5)
    b=''
    for sx in (-1,1):
        g=L('M3.4 -7.6C6 -13 12 -15.4 17 -15',BLK,.95)+L('M2.6 -8.6C4 -14.6 7.4 -17.4 11.4 -18.6',BLK,.95)
        for i in range(4): y=-1.4+i*3.1; g+=L(f'M4.4 {n(y)}Q{n(9.4)} {n(y-1.6)} {n(12.4-i*.5)} {n(y+3.0)}',BLK,1.75)+L(f'M4.4 {n(y)}Q{n(9.4)} {n(y-1.6)} {n(12.4-i*.5)} {n(y+3.0)}','#e8261b',.92)
        g+=L('M4 -4.2C8.6 -4.6 11.6 -5.4 14.2 -8.8',BLK,4.0)+L('M4 -4.2C8.6 -4.6 11.6 -5.4 14.2 -8.8','#e8261b',3.0)
        g+=P('M12.2 -8.4C10.8 -13.4 13.4 -18.6 18 -20.6C17.2 -17.8 17.6 -15.8 18.8 -14.2C19.6 -16.6 21.6 -18.4 24.2 -18.8C25.4 -13 22.4 -7.4 17.4 -6.2C15 -5.6 12.8 -6.4 12.2 -8.4Z','#f0382e',.95)+L('M14 -10.6C13.8 -13.4 14.8 -15.8 16.4 -17.4','#ffb3a6',.7); b+=group(g,f'scale({sx} 1)')
    b+=P('M0 -11C4.4 -11 6.4 -7.4 6.2 -2.8C6 1.8 4.4 4.6 0 4.8C-4.4 4.6 -6 1.8 -6.2 -2.8C-6.4 -7.4 -4.4 -11 0 -11Z','#f0382e',.95)
    for i in range(5): w=5.4-i*.62; y=3.8+i*2.35; b+=P(f'M{n(-w)} {n(y)}Q0 {n(y+1.5)} {n(w)} {n(y)}L{n(w-.5)} {n(y+2.6)}Q0 {n(y+4.0)} {n(-w+.5)} {n(y+2.6)}Z','#f0382e' if i%2 else '#ff5a45',.8)
    for a in (-52,-26,0,26,52): b+=group(P('M0 0C2.2 1.8 2.3 5 0 6.6C-2.3 5 -2.2 1.8 0 0Z','#f0382e',.8),f'translate(0 15.0) rotate({a})')
    b+=''.join(circ(x,-8.4,1.5,BLK)+circ(x,-8.6,1.05,WHT)+circ(x,-8.7,.5,BLK) for x in (-2.6,2.6))+L('M-2.8 -3.4Q0 -1.4 2.8 -3.4','#a5100a',.6)+L('M-3.6 -.2Q0 2 3.6 -.2','#a5100a',.6)
    s+=group(b,'translate(30 21.6) scale(.84)')
    for x,y,k in ((7.4,8.4,1.3),(53,9,1.3),(6.8,25,1.0),(53.4,25,1.0)): s+=''.join(group(P('M0 -.2C-1.2 -1.4 -2.4 -2 -1.6 -3.2C-1 -4 0 -3.4 0 -2.8C0 -3.4 1 -4 1.6 -3.2C2.4 -2 1.2 -1.4 0 -.2Z','#0f9d58',.34),f'translate({x} {y}) scale({k}) rotate({a})') for a in (0,90,180,270))
    s+=rect(0,35.6,60,10,0,'#0a2a78')+rect(0,35.2,60,.46,0,BLK)+text('HELDIG HUMMER',30,41.4,fit('HELDIG HUMMER',50,.02),YEL,track=.02); return plate(YEL,s)
ALL=dict(thor=thor,baker=baker,orient=orient,kattegat=kattegat,flamingo=flamingo,everest=everest,robots=robots,hummer=hummer)
if __name__=='__main__':
    import resvg_py,io; from PIL import Image
    os.makedirs('gen/pl',exist_ok=True); T=[]
    for k,f in ALL.items(): s=f(); open(f'gen/pl/{k}.svg','w').write(s); T.append(Image.open(io.BytesIO(bytes(resvg_py.svg_to_bytes(svg_string=s,width=750)))).convert('RGBA')); print(k,len(s))
    w,h=T[0].size; sh=Image.new('RGB',(w*3+40,h*3+40),'#ddd')
    for i,t in enumerate(T): sh.paste(t,(10+(i%3)*(w+10),10+(i//3)*(h+10)),t)
    sh.save('/tmp/plates.jpg',quality=88)

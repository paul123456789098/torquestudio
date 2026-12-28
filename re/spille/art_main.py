from artlib import *
from art_symbols import SYM
def rays(cx,cy,R,k,fill,off=0): return ''.join(poly([(cx,cy),pt(cx,cy,R,off+i*360/k),pt(cx,cy,R,off+(i+.5)*360/k)],fill) for i in range(k))
def main_glass():
    W,H=74.0,39.2; g=Glass(W,H); a=g.add
    a(rect(0,0,W,H,0,BLUE)); 
    g.defs.append(f'<clipPath id="c"><rect width="{W}" height="{H}"/></clipPath>')
    a(f'<g clip-path="url(#c)">'+rays(37,26,70,30,'#0f56d6',3)+'</g>')
    k=.34  # black key line
    # left: three rising ladders with striped arrows
    cols=[(YEL,'#ffd24a',['50','100','200','250','300'],'BONUS'),(ORG,'#ffa04d',['200','300','400','500','600'],'EKSTRA'),(RED,'#ff7466',['400','600','800','1000','1200'],'SUPER')]
    x0,cw,gp,ch=2.3,5.35,.42,3.36
    a(rect(x0-.75,1.7,3*cw+2*gp+1.5,35.9,1.5,BLK))
    for c,(col,lt,nums,word) in enumerate(cols):
        x=x0+c*(cw+gp)
        for r,t in enumerate(nums):
            y=2.45+(4-r)*(ch+.40); sh=lambda f,x=x,y=y: rect(x,y,cw,ch,.8,f)
            a(sh(col),text(t,x+cw/2,y+ch/2+.72,1.44 if len(t)<4 else 1.30,BLK,track=-.02)); g.cell(sh,x+cw/2,y+ch/2,cw/2,ch/2,f'l{c}{r}')
        yb,yt=36.85,21.5; m=x+cw/2
        head=f'M{n(x)} {n(yt+3.5)}L{n(m)} {n(yt)}L{n(x+cw)} {n(yt+3.5)}L{n(x+cw)} {n(yb-.8)}A.8 .8 0 0 1 {n(x+cw-.8)} {n(yb)}L{n(x+.8)} {n(yb)}A.8 .8 0 0 1 {n(x)} {n(yb-.8)}Z'
        cid=f'a{c}'; g.defs.append(f'<clipPath id="{cid}"><path d="{head}"/></clipPath>')
        a(path(head,col),f'<g clip-path="url(#{cid})">'+''.join(rect(x+.42+i*1.12,yt-1,.46,20,0,CRM) for i in range(5))+'</g>')
        a(rect(m-1.28,yt+4.1,2.56,11.0,.5,col),text(word,m+.62,yt+9.6,1.28,BLK,rot=-90,track=.03)); g.cell(lambda f,h=head: path(h,f),m,(yt+yb)/2+1,cw/2,7.2,f'a{c}')
    # centre: the name, three windows, hold lamps
    lg,dots=logo(23.0,2.2,28.0,WHT); a(lg)
    for (dx,dy,dr,f) in dots: g.cell(lambda f,dx=dx,dy=dy,dr=dr: circ(dx,dy,dr+.5,f),dx,dy,dr+.35,dr+.35,'dot')
    g.cell(lambda f: rect(22.2,5.0,29.6,8.6,1,f),37,9.2,15,4.2,'logo')
    bx,by,bw,bh=20.9,14.6,32.2,23.0
    a(rect(bx-.35,by-.35,bw+.7,bh+.7,1.9,BLK),rect(bx,by,bw,bh,1.6,YEL)); 
    for i in range(3):
        cx=37+(i-1)*10.4; wx,wy,ww,wh=cx-4.45,by+1.35,8.9,13.6
        a(rect(wx-.36,wy-.36,ww+.72,wh+.72,1.15,BLK)); 
        sh=lambda f,wx=wx: rect(wx,by+16.55,ww,4.9,1.0,f); a(rect(wx-.32,by+16.23,ww+.64,5.54,1.25,BLK),sh(SKY),text('HOLD',cx,by+19.95,1.75,DEEP,track=.02)); g.cell(sh,cx,by+19,ww/2,2.45,f'h{i}')
    # corner pins of the yellow field so it is lit as one box
    g.cell(lambda f: path(f'M{n(bx)} {n(by)}h{n(bw)}v1h{n(-bw)}Z',f),37,by+.6,15,.8,'frame')
    # right: the wheel
    cx,cy,R=62.85,11.75,9.45; a(circ(cx,cy,R+.38,BLK)); vals=['10','20','30','50','10','40','20','100','10','30','20','50','10','40','20','200']; pal=[YEL,ORG,YEL,RED]
    for i,v in enumerate(vals):
        w=360/16; a0,a1=i*w-w/2+.9,i*w+w/2-.9; col={'10':YEL,'20':ORG,'30':YEL,'40':ORG,'50':RED,'100':SKY,'200':GRN}[v]
        sh=lambda f,a0=a0,a1=a1: ring(cx,cy,5.45,R,a0,a1,f); a(sh(col)); p=pt(cx,cy,7.35,i*w); a(text(v,p[0],p[1],1.12 if len(v)<3 else .92,BLK,rot=0).replace('/>',f' transform="rotate({n(i*w)} {n(p[0])} {n(p[1])}) translate(0 .02)"/>',1)); q=pt(cx,cy,7.7,i*w); g.cell(sh,q[0],q[1],1.7,1.9,f'w{i}')
    a(circ(cx,cy,5.15,DEEP),circ(cx,cy,4.8,WHT)); a(text('SUPER',cx,cy-.42,1.5,RED,track=-.01),text('JACKPOT',cx,cy+1.72,1.13,BLUE,track=-.01)); g.cell(lambda f: circ(cx,cy,4.85,f),cx,cy,4.4,4.4,'hub')
    # four stakes
    sx,sy,sw,shh=54.5,23.35,8.35,6.55; a(rect(sx-.45,sy-.45,2*sw+.62+.9,2*shh+.6+.9,1.5,BLK))
    for i,(big,small,col) in enumerate((('25','ØRE',GRN),('50','ØRE',SKY),('1','KR.',VIO),('2','KR.',PINK))):
        x=sx+(i%2)*(sw+.62); y=sy+(i//2)*(shh+.6); sh=lambda f,x=x,y=y: rect(x,y,sw,shh,1.05,f); a(sh(col)); 
        C=2.55; w1=textw(big,C,track=-.03); w2=textw(small,1.02); L=x+sw/2-(w1+.32+w2)/2; a(text(big,L,y+shh/2+C/2,C,BLK,al='l',track=-.03),text(small,L+w1+.32,y+shh/2+C/2,1.02,BLK,al='l')); g.cell(sh,x+sw/2,y+shh/2,sw/2,shh/2,f's{i}')
    holes=[[37+(i-1)*10.4-4.45,by+1.35,8.9,13.6,.85] for i in range(3)]
    return g,holes
if __name__=='__main__':
    g,h=main_glass(); open('gen/main_art.svg','w').write(g.svg(4096)); open('gen/main_ids.svg','w').write(g.svg(1024,True)); json.dump(dict(w=g.w,h=g.h,lamps=g.lamps,holes=h),open('gen/main.json','w'))
    hs=''.join(rect(*q,'#fbf6ea') for q in h); png(g.svg(1800).replace('</svg>',hs+'</svg>'),'/tmp/main.png'); print(len(g.lamps),'lamps',len(g.svg(100)))

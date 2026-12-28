import os,sys; os.environ['OG_ROOT']='/home/claude/og/bl'; os.environ['OG_OUT']='/home/claude/og/out'
sys.path.insert(0,'/home/claude/og/bl'); from kit import *; import olive
reset(); gpu(24); t=olive.make(int(sys.argv[-1]) if sys.argv[-1].isdigit() else 11)
bark=mat('bark',color=(.20,.17,.14),rough=.9); leaf=mat('leaf',color=(.085,.11,.055),rough=.45)
o=mesh('tr',t.v,t.f,bark,True); lv=[];lf=[]
for p,d,n,L,fl in t.leaf:
    b=np.cross(d,n)*L*.145; i=len(lv); m=p+d*L*.45; lv+=[p,m+b+n*L*.03,p+d*L,m-b+n*L*.03]; lf+=[(i,i+1,i+2),(i,i+2,i+3)]
mesh('lf',lv,lf,leaf); mesh('g',[(-9,0,-9),(9,0,-9),(9,0,9),(-9,0,9)],[(0,1,2,3)],mat('floor','floor'))
sun(-25,52,7,(1,.87,.70)); sky(-25,52,.085); camera((0,1.8,8.5),(0,2.1,0),40,rx=900,ry=900); render('tree',70,24,exposure=.7)

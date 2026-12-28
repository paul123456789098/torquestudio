import sys; sys.path.insert(0,'/home/claude/work/film'); from comp import *; import lab,json
M=json.load(open('/home/claude/work/film/out/m_v.json')); T=cv2.imread('/home/claude/work/bl/tex/print_jar.png')[...,::-1]; D='/mnt/user-data/uploads/claude-blend/out/re_opply/film/v1/'
for n,turn in ((36,0),(14,np.pi)):
    a,al=loada(D+f'{n:04d}.exr'); h,w=al.shape; q=a+back(h,w)*(1-al)[...,None]; o=film(q,ev=.35); o=lab.stamp(o,M[n]['m'],T,turn,M[n]['c']*w*.35); save(f'/home/claude/work/film/out/full/p{n}.jpg',grain(o,1,.022),93); print(n,M[n]['c'])
a=cv2.imread('/home/claude/work/film/out/full/p36.jpg'); b=cv2.imread('/home/claude/work/film/out/full/p14.jpg'); cv2.imwrite('/home/claude/work/shots/v.jpg',np.vstack([a[700:1050,600:1320],b[600:1050,700:1420]]))

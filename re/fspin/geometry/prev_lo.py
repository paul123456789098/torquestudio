from prev import *; from glb import read
reset(); studio()
al=mat('al',(.50,.50,.52),1,.27); red=mat('red',(.62,.012,.012),1,.22,.6); st=mat('steel',(.62,.6,.57),1,.25); cb=mat('carbon',(.035,.035,.038),0,.42); ti=mat('ti',(.42,.38,.34),1,.3)
for n,m in(('rim',al),('nut',red),('axle',st),('disc',cb),('bell',ti),('bobbins',st),('caliper',red)):
    if len(sys.argv)>1 and n in sys.argv[1].split(','): continue
    a=read(f'lo_{n}.glb')[0]; mesh(n,a[1],a[3],a[2],m,1)
if len(sys.argv)>2: cam((.8,.2,.1),(.03,0,0),62)
else: cam((.95,-.42,.30),(.10,0,0),110)
render('/home/claude/work/c_lo.png',1000,800,20,.7)

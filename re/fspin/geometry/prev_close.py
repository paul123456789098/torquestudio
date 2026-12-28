from prev import *
reset(); studio()
al=mat('al',(.50,.50,.52),1,.27); red=mat('red',(.62,.012,.012),1,.22,.6); st=mat('steel',(.62,.6,.57),1,.25); cb=mat('carbon',(.035,.035,.038),0,.42); ti=mat('ti',(.42,.38,.34),1,.3)
v=sys.argv[1]
if v=='hub':
    for f,m in(('rim_0.9',al),('nut_0.6',red),('axle_0.8',st),('disc_0.9',cb),('bell_0.7',ti),('bobbins_0.6',st),('caliper_0.9',red)): npz(f+'.npz',m)
    cam((.95,-.42,.30),(.10,0,0),110)
if v=='cal':
    npz('caliper_0.9.npz',red); npz('disc_0.9.npz',cb); npz('bell_0.7.npz',ti); npz('bobbins_0.6.npz',st); npz('axle_0.8.npz',st)
    cam((.9,.35,-.25),(.03,.04,-.02),80); area((1,1,.6),(.8,.8),40)
render(f'/home/claude/work/c_{v}.png',1000,800,24,.7)

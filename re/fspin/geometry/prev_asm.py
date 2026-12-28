from prev import *
from tyre import tyre
reset(); studio()
R=.0
al=mat('al',(.50,.50,.52),1,.27); red=mat('red',(.62,.012,.012),1,.22,.6); st=mat('steel',(.62,.6,.57),1,.25); cb=mat('carbon',(.035,.035,.038),0,.42); ti=mat('ti',(.42,.38,.34),1,.3); rub=mat("rub",(.022,.021,.021),0,.5)
rh=sys.argv[2] if len(sys.argv)>2 else '1.4'
P=[npz(f'rim_{rh}.npz',al),npz('nut_1.0.npz',red),npz('axle_1.0.npz',st),npz('disc_1.0.npz',cb),npz('bell_1.0.npz',ti),npz('bobbins_1.0.npz',st),npz('caliper_1.2.npz',red)]
(o,i)=tyre(); T=mesh('tyre',o[0],o[1],o[2],rub); T2=mesh('liner',i[0],i[1],i[2],rub)
v=sys.argv[1]
if v=='front': cam((2.2,-.95,.35),(.12,0,0),85)
if v=='close': cam((1.0,-.35,.42),(.12,-.02,.06),85)
if v=='explode':
    off={'rim':.35,'nut':1.05,'axle':-.55,'disc':-.28,'bell':-.28,'bobbins':-.28,'caliper':-.28}
    for p in P:
        for k,d in off.items():
            if p.name.startswith(k): p.location.x+=d
    cam((2.6,-3.2,.9),(.15,0,0),60); area((0,-3,2),(3,1),120)
render(f'/home/claude/work/p_{v}.png',1000,900 if v!='explode' else 640,int(sys.argv[3]) if len(sys.argv)>3 else 20,.6)

from prev import *
reset(); studio()
npz('plate_1.5.npz',mat('red',(.62,.012,.012),1,.28,.4)).location=(0,0,-.2)
b=mat('blk',(.02,.02,.022),0,.45); o=npz('lamp_1.5.npz',b); o.location=(0,-.5,.25)
cam((1.3,-1.9,.5),(0,-.2,.05),60); area((-.6,-2,1.2),(1,1),40); render('/home/claude/work/c_f.png',1000,800,24,.7)

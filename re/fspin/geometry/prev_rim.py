from prev import *
reset(); studio()
npz(sys.argv[1],mat('al',(.55,.55,.57),1,.28))
cam((1.55,-.75,.35),(.12,0,0),75); render('/home/claude/work/p_rim.png',900,900,int(sys.argv[2]) if len(sys.argv)>2 else 24)

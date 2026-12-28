# a piece of a shot at full size: crop.py script frame x0 y0 x1 y1 (parts of the picture, from the top left) out spp
import sys,os,subprocess
s,k,x0,y0,x1,y1,o,spp=sys.argv[1:9]
code=open('/home/claude/w/bh/claude-blend/assets/re_causa/film/'+s).read(); W,H=2112,1152
code=code.replace("film(CFG.get('name'","r_=sc.render; r_.use_border=True; r_.use_crop_to_border=False; r_.border_min_x,r_.border_max_x,r_.border_min_y,r_.border_max_y=%s,%s,1-%s,1-%s\nfilm(CFG.get('name'"%(x0,x1,y1,y0))
open('/tmp/_crop.py','w').write("import os\nCFG=dict(gpu=False,frames=[%s],name='crop_%s',spp=%s,budget=1e9)\n"%(k,o,spp)+code)
os.system("rm -f /home/claude/w/bh/claude-blend/out/re_causa/film/crop_%s/%04d.exr"%(o,int(k))); r=subprocess.run(['/home/claude/w/bvenv/bin/python','/tmp/_crop.py'],env=dict(os.environ,HOME='/home/claude/w/bh'),capture_output=True,text=True); print('\n'.join(l for l in (r.stdout+r.stderr).splitlines() if 'rror' in l or l.startswith('[')))
from dev import *
y=develop('crop_'+o,int(k),-1.05,.006); a,b,c,d=int(float(x0)*W)+2,int(float(x1)*W)-2,int(float(y0)*H)+2,int(float(y1)*H)-2; save('r/crop_%s.jpg'%o,y[c:d,a:b])

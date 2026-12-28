# render a todo list here on the processor: python3.13 runlist.py todo.json out_dir
import sys,json,os
t=json.load(open(sys.argv[1])); O=sys.argv[2]; os.makedirs(O,exist_ok=True); F=[(O+'/'+f[0]+'.exr',f[1]) for f in t['frames']]; F=[f for f in F if not os.path.exists(f[0])]
if F: sys.argv=[t['script'],str(t['w']),str(t['h']),str(t['spp']),F[0][0]]+t['args'].split(); exec(compile(open('/home/claude/film/'+t['script']).read(),t['script'],'exec'),{'__name__':'run','FRAMES':F,'DEADLINE':9e18})

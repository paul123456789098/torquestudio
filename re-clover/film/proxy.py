# small rehearsal frames of a todo list here: python3.13 proxy.py todo.json out_dir w h spp [names...]
import sys,json,os
t=json.load(open(sys.argv[1])); O=sys.argv[2]; os.makedirs(O,exist_ok=True); W,H,S=sys.argv[3:6]; N=sys.argv[6:]; F=[(O+'/'+f[0]+'.exr',f[1]) for f in t['frames'] if not N or f[0] in N]; F=[f for f in F if not os.path.exists(f[0])]
if F: sys.argv=[t['script'],W,H,S,F[0][0]]+t['args'].split(); exec(compile(open('/home/claude/film/'+t['script']).read(),t['script'],'exec'),{'__name__':'run','FRAMES':F,'DEADLINE':9e18})

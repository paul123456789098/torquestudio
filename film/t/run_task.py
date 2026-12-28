# runs a mac task here at small size to catch errors: python3.13 t/run_task.py bl/t010.py W S
import sys,os,time,builtins
FILM='/home/claude/film'; OUTF='/home/claude/film/look'; T0=time.time(); src=open(sys.argv[1]).read(); _op=open
def fix(p,*a,**k): return _op(p.replace('/root/claude-blend/assets/re_vera/film','/home/claude/film') if isinstance(p,str) else p,*a,**k)
builtins.open=fix
src=src.replace("W='2560'","W='%s'"%sys.argv[2]).replace("S='96'","S='%s'"%sys.argv[3]); exec(compile(src,'task','exec'),dict(__name__='__task__',left=lambda:500,FILM=FILM,OUTF=OUTF,TASK='x'))

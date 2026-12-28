# renders one take here, slowly, next to other work: nice -n 19 python3.13 t/cpu.py docs
import sys,os,time,builtins; _op=open; FILM='/home/claude/film'; OUTF='/home/claude/film/frames/final'; src=_op('/home/claude/film/bl/t_%s.py'%sys.argv[1]).read(); STOP='/tmp/cpu_stop'
exec(compile(src,'task','exec'),dict(__name__='__task__',left=lambda:0 if os.path.exists(STOP) else 1e9,FILM=FILM,OUTF=OUTF,TASK='x',STEP=1))

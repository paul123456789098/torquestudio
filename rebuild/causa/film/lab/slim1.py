# the renderer's file -> only what is needed, in a process of its own: slim1.py src dst
import sys,os,numpy as np
s=open('/home/claude/f/world.py').read(); i=s.index('def slim('); j=s.index('\ndef ',i+5); exec(s[i:j]); slim(sys.argv[1],sys.argv[2]); print(sys.argv[2],os.path.getsize(sys.argv[2])//1024,'KB')

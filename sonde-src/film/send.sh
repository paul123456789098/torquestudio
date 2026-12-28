#!/bin/bash
# copy sources to the hand-over folder and print the list for the commit tool
rm -rf /mnt/user-data/outputs/_f; mkdir -p /mnt/user-data/outputs/_f; cd /home/claude/work/film; L=(${@:-fx.py racks.py hall.py bedset.py n1.py worker.py todo.json}); python3 - "${L[@]}" <<'P'
import sys,json,shutil,os
o=[]
for f in sys.argv[1:]:
    n=f.replace('/','__'); shutil.copy(f if os.path.exists(f) else '../bl/'+f,'/mnt/user-data/outputs/_f/'+n); o.append({"stagedPath":"/mnt/user-data/outputs/_f/"+n,"devicePath":"/Users/pavlolobodiuk/claude-blend/assets/re_sonde/film/"+f})
print(json.dumps(o))
P

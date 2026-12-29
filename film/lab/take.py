# frames that have come from the Mac go to final/; their cameras are taken from cams/ (bl/cams_out.py)
import os,shutil,glob
F='/home/claude/og/film/'; U='/mnt/user-data/uploads/claude-blend/out/re_obragris/film/'; n=0
A={'bay_b':'bay'}   # rooms that were lit once more stand in for the first ones
for f in sorted(glob.glob(U+'*/*.exr')):
    s,k=f[len(U):-4].split('/',1)
    if s=='t_bay' or any(os.path.exists(U+a+'/'+k+'.exr') for a,b in A.items() if b==s): continue
    s=A.get(s,s); o=F+'final/'+s+'/'
    if os.path.exists(o+k+'.exr') and os.path.getsize(o+k+'.exr')==os.path.getsize(f): continue
    if s=='well_l' or os.path.exists(F+'final_0/'+s+'/'+k+'.exr'): continue   # see letters.py
    os.makedirs(o,exist_ok=True); shutil.copyfile(f,o+k+'.exr'); n+=1
    for e in('.npy','.json'): shutil.copyfile(F+'cams/'+s+'/'+k+e,o+k+e)
    open(o+k+'.done','w').write('mac')
print('taken',n,{os.path.basename(d[:-1]):len(glob.glob(d+'*.exr')) for d in sorted(glob.glob(F+'final/*/'))})

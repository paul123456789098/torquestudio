# film version: scenes for Blender and the page into the branch folder; pushed only to re/opply
import shutil,os,subprocess,sys,re
assert not any(a.startswith('-') for a in sys.argv[1:]),'usage: commit2.py "message"'
D='/home/claude/torquestudio/lp/site/opply/rebuild/film'; W='/home/claude/work'; os.chdir(W); g=['git','-C','/home/claude/torquestudio']
assert subprocess.check_output(g+['branch','--show-current'],text=True).strip()=='re/opply'
def put(a,b): os.makedirs(os.path.dirname(b),exist_ok=True); shutil.copy2(a,b)
for d in ('page','scenes','tools'): shutil.rmtree(D+'/'+d,ignore_errors=True)
for n in sorted(os.listdir('src2')): put('src2/'+n,D+'/page/'+n)
for n in sorted(os.listdir('film')):
    if n.endswith(('.py','.sh','.json')) and not n.startswith(('t_','q.')): put('film/'+n,D+'/scenes/'+n)
for n in ('gobo.py','rivals.html','rivals.mjs','build2.mjs','dev2.sh','shot2.mjs','shotm.sh','sheet3.py','chk2.mjs','drag2.mjs','touchm.mjs','poster2.mjs','rest.mjs','crop.py','clip.mjs','run.mjs','nav.mjs','phonechk.mjs','phoneload.mjs','touchf.mjs','stops.mjs','restall.mjs','hand.mjs','edges.mjs','dark.mjs','darkmap.py','commit2.py'):
    if os.path.exists(n): put(n,D+'/tools/'+n)
bad=re.compile('|'.join(open('/tmp/words.txt').read().split()),re.I); hit=[]
for r,_,fs in os.walk(D):
    for f in fs:
        p=os.path.join(r,f)
        if f=='commit2.py': continue
        try: t=open(p,encoding='utf8').read()
        except UnicodeDecodeError: continue
        if bad.search(t): hit.append(p+': '+bad.search(t).group(0))
print('words to clean:',hit); assert not hit
subprocess.run(g+['add','-A','lp/site/opply/rebuild/film'],check=True); print(subprocess.check_output(g+['diff','--cached','--stat'],text=True)[-900:]); print(subprocess.check_output(['du','-sh',D],text=True))
if len(sys.argv)>1: subprocess.run(g+['commit','-q','-m',sys.argv[1]],check=True); subprocess.run(g+['push','origin','re/opply'],check=True); print(subprocess.check_output(g+['log','--oneline','-3'],text=True))

# one render after another; jobs.txt can grow while it runs: name | script and arguments
import subprocess,time,os,sys,re
os.chdir('/home/claude/work/film');tries={}
def orphan():
    r=subprocess.run(['pgrep','-af','python3 sc/'],capture_output=True,text=True).stdout.strip().split('\n')
    return [l for l in r if 'sc/' in l and 'pgrep' not in l]
o=orphan()
if o:
    pid=int(o[0].split()[0]);m=re.search(r'out=(fin/_(\w+)\.exr)',o[0]);t=time.time()
    while os.path.exists(f'/proc/{pid}') and 'Z' not in open(f'/proc/{pid}/stat').read().split()[2]: time.sleep(2)
    time.sleep(2)
    if m and os.path.exists(m[1]) and os.path.getmtime(m[1])>t and 'done' in open(f'fin/{m[2]}.log').read():
        os.rename(m[1],f'fin/{m[2]}.exr')
        if os.path.exists(f'fin/_{m[2]}.json'): os.rename(f'fin/_{m[2]}.json',f'fin/{m[2]}.json')
        open('queue.log','a').write(f'{time.strftime("%H:%M")} {m[2]} adopted\n')
while True:
    jobs=[l.strip().split('|') for l in open('jobs.txt') if '|' in l and not l.startswith('#')];todo=None
    for n,c in jobs:
        n=n.strip();done=os.path.exists(f'fin/{n}.exr') or os.path.exists(f'fin/{n}.ok')
        if not done and tries.get(n,0)<5: todo=(n,c.strip());break
    if not todo: time.sleep(10);continue
    n,c=todo;tries[n]=tries.get(n,0)+1;t=time.time();tmp=f'fin/_{n}.exr'
    p=subprocess.Popen(['python3']+c.split()+([f'out={tmp}'] if 'out=' not in c else []),stdout=open(f'fin/{n}.log','w'),stderr=subprocess.STDOUT)
    r=p.wait()
    if os.path.exists(tmp) and r==0:
        os.rename(tmp,f'fin/{n}.exr')
        if os.path.exists(f'fin/_{n}.json'): os.rename(f'fin/_{n}.json',f'fin/{n}.json')
    elif 'out=' in c and r==0: open(f'fin/{n}.ok','w').write('1')
    open('queue.log','a').write(f'{time.strftime("%H:%M")} {n} code {r} {round((time.time()-t)/60,1)} min\n')
    if r!=0: time.sleep(20)

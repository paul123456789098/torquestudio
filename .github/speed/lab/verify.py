#!/usr/bin/env python3
# verify.py <branch> <page path> [<page path>...] [--no-probe] : independent check of a finished page branch against origin/main
import subprocess,sys,os,json,time,re,signal
A=[a for a in sys.argv[1:] if not a.startswith('--')]; NOPROBE='--no-probe' in sys.argv; PT=int(os.environ.get('VP','8600'))
br,pages=A[0],A[1:]; K='/home/claude/kitwt/.github/speed/kit'; O='/home/claude/w/orch'; name=br.replace('/','_'); WT=f'{O}/{name}'; OUT=f'{O}/out/{name}'; os.makedirs(OUT,exist_ok=True)
def sh(c,**k):
    if os.environ.get('INLAB') and c.startswith('lab '): c=c[4:]
    k.setdefault('timeout',3000)
    return subprocess.run(c,shell=True,capture_output=True,text=True,**k)
G='git -C /home/claude/opt '
sh(G+'fetch -q origin main '+br)
sha=sh(G+f'rev-parse --verify -q refs/heads/{br}').stdout.strip() or sh(G+f'rev-parse --verify -q origin/{br}').stdout.strip(); assert len(sha)==40,br
sh(G+f'worktree remove --force {WT}'); r=sh(G+f'worktree add --detach {WT} {sha}'); 
base=sh(G+f'merge-base origin/main {sha}').stdout.strip()
ch=sh(G+f'diff --name-status {base} {sha}').stdout.strip().split('\n')
print('BRANCH',br,sha[:8],'from',base[:8],'| changed files',len(ch)); 
top={}
for l in ch:
    p=l.split('\t')[-1]; k='/'.join(p.split('/')[:3]) if p.startswith('lp/') else p.split('/')[0]; top[k]=top.get(k,0)+1
print('  areas:',top)
srv=[subprocess.Popen(['node',K+'/serve.js',d,str(p)],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL) for d,p in ((O+'/base',PT),(WT,PT+1))]; time.sleep(1.2)
def clean(t): return '\n'.join(l for l in t.split('\n') if not re.search(r'agent-proxy|api\.cal\.com|llowed|README|Free plan',l))
try:
    for pg in pages:
        n=re.sub(r'\W+','_',pg).strip('_') or 'home'
        print('\nPAGE',pg)
        for prof in ('desk','phone'):
            t=clean(sh(f'lab node {K}/smoke.js http://127.0.0.1:{PT+1}{pg} {OUT}/{n}-{prof}-smoke.png 15000 {prof}',timeout=900).stdout); e=re.search(r'errors: (.*)',t); b=re.search(r'bad requests: (.*)',t); print(f'  {prof}: errors {e.group(1)[:300] if e else t[:200]} | bad requests {b.group(1)[:200] if b else "?"}')
        if not NOPROBE:
            for prof,ex in (('phone','--phone'),('desk','--size 1100x620')):
                res=[]
                for tag,port in (('before',PT),('after',PT+1)):
                    j=f'{OUT}/{n}-{prof}-{tag}.json'; sh(f'lab node {K}/probe.js http://127.0.0.1:{port}{pg} {ex} --depths 3 --settle 10 --json {j}',timeout=1500)
                    try:
                        o=json.load(open(j)); L=o['load']; R=o.get('rest',[]); M=o.get('move',{}); res.append(dict(fcp=L['fcp'],lcp=L['lcp'],quiet=L['quietAfterMs'],req=L['requests'],KB=L['bytes']//1024,LTsum=L['longTaskSum'],LTmax=L['longTaskMax'],rest=[round(r['perFrame'],1) for r in R],js=[round(r['main'],1) for r in R],over50=M.get('over50'),tex=M.get('texUploads'),lay=round(M.get('layoutsPerSec',0))))
                    except Exception as x: res.append({'error':str(x)[:80]})
                if len(res)==2 and 'error' not in res[0] and 'error' not in res[1]:
                    print(f'  {prof}: '+' · '.join(f'{k} {res[0][k]}→{res[1][k]}' for k in res[0]))
                else: print('  ',prof,res)
        for prof in ('desk','phone'):
            for tag,port in (('A',PT),('B',PT+1)): sh(f'lab node {K}/shots.js http://127.0.0.1:{port}{pg} {OUT}/{n}-{prof}-{tag} {prof} 5 9000',timeout=1200)
        print('  shots in',OUT)
finally:
    for s in srv: s.send_signal(signal.SIGTERM)

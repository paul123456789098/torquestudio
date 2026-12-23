import re,subprocess,sys,os,glob
root=sys.argv[1]; bad=0;n=0
for f in glob.glob(root+'/**/*.html',recursive=True):
    if '/.github/' in f: continue
    s=open(f,encoding='utf-8',errors='ignore').read()
    for i,m in enumerate(re.finditer(r'<script([^>]*)>(.*?)</script>',s,re.S)):
        a,b=m.groups()
        if 'src=' in a or not b.strip() or 'json' in a or 'x-shader' in a or 'importmap' in a or 'x-' in a or 'speculationrules' in a: continue
        p='/tmp/sx.mjs' if 'module' in a else '/tmp/sx.js'
        open(p,'w').write(b); r=subprocess.run(['node','--check',p],capture_output=True,text=True); n+=1
        if r.returncode: bad+=1; print(f,i,r.stderr.strip().split('\n')[-1][:120], r.stderr[:160])
print('scripts',n,'bad',bad)

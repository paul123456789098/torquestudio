import json,sys
D=json.load(open(sys.argv[1])); S=sorted(D['sec'].items(),key=lambda t:t[1]); H=int(sys.argv[2]); T=float(sys.argv[3]) if len(sys.argv)>3 else .012; ST=D['step']
def at(y): n=[k for k,v in S if v<=y+1][-1]; return f"{n}+{round(y-D['sec'][n])}"
run=[]
def shut():
    if len(run)>1: a,b=run[0][0]-ST,run[-1][0]; print('still',at(a),'->',at(b),round((b-a)/H,2),'screens; moving share max',round(max(r[2] for r in run),4))
    run.clear()
for r in D['res']: run.append(r) if r[2]<T else shut()
shut(); marks=' .:-=+*#%@'
for i,(k,v) in enumerate(S):
    e=S[i+1][1] if i+1<len(S) else 1e9; print(f'{k:5}',''.join(marks[min(9,int((f**.5)*10))] for y,m,f,g in D['res'] if v<=y<e))

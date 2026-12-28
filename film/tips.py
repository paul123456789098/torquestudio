# where the ends of the twelve leaves are at every moment, for their names on the page. needs bpy: python3.13 tips.py out.json
import sys; exec(compile(open('/home/claude/film/bl/film.py').read(),'film','exec')); start(64,36,1); mp=paper(prn=TEX+'/print.png'); mb=board(); mc=cloth('cover',None,.055,True); o=carved('block.npz',mp,mb,mc); s=Sheets(o,mp); P=[]
ends=[q['fv'][-2:].mean(0,keepdims=True) for q in s.L]
for i in range(25):
    u=i/24; P.append([[round(float(x),2) for x in s.move(j,ends[j],u)[0]]+[round(float(s.place(j,u)[0]),2)] for j in range(12)])
json.dump(dict(keep=s.KEEP,p=P),open(sys.argv[1],'w'),separators=(',',':')); print('tips',len(P))

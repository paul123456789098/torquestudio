# every camera of the film as numbers, no set needed
import sys,json,math; sys.path.insert(0,'/home/claude/film')
import film as FI,moves as MV,table as TB,faq as FQ
from film import *
def m(c):
    a,b=D2R(c['yaw']),D2R(c['pit']); f=(math.cos(a)*math.cos(b),math.sin(a)*math.cos(b),math.sin(b)); r=(math.sin(a),-math.cos(a),0); u=(r[1]*f[2]-r[2]*f[1],r[2]*f[0]-r[0]*f[2],r[0]*f[1]-r[1]*f[0]); return [[round(v,6) for v in(r[i],u[i],-f[i])] for i in range(3)]
def meta(c,turn,th,aim_): return dict(p=[round(v,5) for v in c['p']],m=m(c),mm=round(c['mm'],4),sx=round(c['sx'],5),sy=round(c['sy'],5),turn=round(turn,4),th=[round(v,5) for v in th],aim=[round(v,4) for v in aim_],focus=round(c['f'],3))
o=dict(pl={},mv={},four=FOUR)
for k in 'HVCGRMTFX': o['pl'][k]=meta(cam(k),MV.TN[k],[CELL[k]/4]*3,AIM[k])
one=lambda k,x:(lambda q: dict(meta(q['cam'],q['turn'],q['th'],q['aim']),four=q['four']))(MV.at(k[0],k[1],x)); o['path']={}; o['u']={}
# the page counts in frames: they stand closer where near things pass, so equal steps look equally long
def at_(U,w): n=len(U)-1; j=min(int(w*n),n-1); return U[j]+(U[j+1]-U[j])*(w*n-j)
for k,U in MV.U.items(): n=len(U)-1; o['mv'][k]=[one(k,x) for x in U]; o['u'][k]=[round(i/n,6) for i in range(n+1)]; o['path'][k]=[one(k,at_(U,i/(4*n))) for i in range(4*n+1)]
B=TB.B; T=[]
for (x,y,a) in TB.TK:
    M=B@Matrix.Translation((x,y,.0011))@Matrix.Rotation(math.radians(a),4,'Z'); w=lambda px,py:[round(v,6) for v in M@Vector(((px/1500-.5)*TB.TW,(1-py/1980)*TB.TH,0))]; T.append([w(110,250),w(1390,250),w(110,1530)])
o['tickets']=T; r=json.load(open('/home/claude/film/faq.json')); O=Vector(r['o']); o['windows']=[[[round(v,4) for v in O+FQ.R*x+FQ.D*(d-.13)+Vector((0,0,z-O.z))] for x,z in((x0,z1),(x1,z1),(x1,z0),(x0,z0))] for x0,x1,z0,z1,d in r['w']]
o['coin']=[round(v,5) for v in TB.M@Vector(TB.COIN)]; json.dump(o,open('/home/claude/film/cams.json','w')); print('ok',len(json.dumps(o)))

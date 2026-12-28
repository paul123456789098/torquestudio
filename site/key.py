# the twelve places that matter, at any size: key.py W H D prefix
import json,subprocess,sys
W,H,D,p=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),sys.argv[4]; P='/home/claude/work/prev/'
S=[("()=>O.go(0,true)",W*.5,H*.5),("()=>O.go(480,true)",-1,-1),("()=>O.go(O.gate.y0+O.gate.T.first+O.gate.T.step,true)",W*.62,H*.4),("()=>O.go(O.gate.y0+O.gate.len,true)",-1,-1),("()=>O.go(O.hand.y0,true)",W*.62,H*.5),("()=>O.go(O.face.y0-46,true)",W*.4,H*.5),("()=>O.go(O.twin.y0+O.S.H*.75,true)",-1,-1),("()=>O.go(O.walk.y0-O.S.H*.3,true)",-1,-1),("()=>O.go(O.tow.y0+O.tow.len*.5,true)",-1,-1),("()=>O.go(O.list.y0-54,true)",W*.6,H*.5),("()=>O.go(1e7,true)",-1,-1),("()=>{O.item.open('vitrine')}",W*.6,H*.5),("()=>{O.item.close()}",-1,-1),("()=>{O.api.add('nulla');O.api.add('subject');O.bag.open()}",W*.3,H*.6)]
sh=[]; k=0
for js,mx,my in S:
    s=dict(js=js,mx=mx,my=my,n=70,dt=.05,rest=7)
    if 'close' not in js: s['o']=f'{P}{p}{k:02d}.jpg'; k+=1
    sh.append(s)
a=dict(w=W,h=H,d=D,pre="async()=>{O.gate.end();await O.walk.load();document.head.insertAdjacentHTML('beforeend','<style>.lb::after{animation:none!important}.lb.on::after{opacity:0!important}</style>')}",shots=sh)
r=subprocess.run(['python3','shoot.py',json.dumps(a)],capture_output=True,text=True); print('\n'.join(l for l in r.stdout.split('\n') if 'ERR' in l or 'FAIL' in l or 'LOG w' in l)); subprocess.run(['../fit.sh',f'{p}sheet.jpg','4','500']+[f'{p}{i:02d}.jpg' for i in range(k)])

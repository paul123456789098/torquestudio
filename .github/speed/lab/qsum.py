import json,sys,collections
for f in sys.argv[1:]:
  ev=json.load(open(f))
  P=sorted([e for e in ev if e['name']=='DirectRenderer::DrawRenderPass'],key=lambda e:e['ts'])
  Q=sorted([e for e in ev if e['name']=='SoftwareRenderer::DoDrawQuad'],key=lambda e:e['ts'])
  F=sorted([e for e in ev if e['name']=='SoftwareRenderer::FinishDrawingFrame'],key=lambda e:e['ts'])
  # frames: groups of passes between FinishDrawingFrame events
  ends=[e['ts'] for e in F];fr=[];i=0
  for t in ends:
    g=[]
    while i<len(P) and P[i]['ts']<=t: g.append(P[i]);i+=1
    fr.append(g)
  fr=[g for g in fr if g]
  tot=[sum(e.get('dur',0) for e in g)/1000 for g in fr];n=[len(g) for g in fr]
  print(f,'frames',len(fr),'passes/frame',sorted(n)[len(n)//2],'ms/frame median',round(sorted(tot)[len(tot)//2],1),'max',round(max(tot),1))
  g=max(fr,key=len)
  for e in g:
    qs=[q.get('dur',0)/1000 for q in Q if e['ts']<=q['ts']<=e['ts']+e.get('dur',0)]
    if e.get('dur',0)>1500: print('   pass',e['args'].get('id'),'quads',e['args'].get('NumberOfQuads'),round(e.get('dur',0)/1000,1),'ms; heaviest',[round(x,1) for x in sorted(qs,reverse=True)[:8]])

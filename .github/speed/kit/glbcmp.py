import json,struct,sys
def J(f):
    b=open(f,'rb').read(); ln=struct.unpack('<I',b[12:16])[0]; return json.loads(b[20:20+ln])
a,b=J(sys.argv[1]),J(sys.argv[2])
def nodes(j): return [(n.get('name'),n.get('mesh'),n.get('translation'),n.get('rotation'),n.get('scale'),n.get('matrix'),n.get('children')) for n in j.get('nodes',[])]
def mats(j): return [m.get('name') for m in j.get('materials',[])]
def prims(j):
    out=[]
    for m in j.get('meshes',[]):
        for p in m['primitives']:
            out.append((m.get('name'),j['materials'][p['material']].get('name') if 'material' in p else None,{k:(j['accessors'][v]['componentType'],j['accessors'][v]['type'],j['accessors'][v].get('normalized',False)) for k,v in sorted(p['attributes'].items())}))
    return out
na,nb=nodes(a),nodes(b)
print('nodes same:',na==nb, len(na),len(nb)); 
if na!=nb:
    for x,y in zip(na,nb):
        if x!=y: print('   A',x,'\n   B',y)
print('materials same:',mats(a)==mats(b),mats(a)[:12], '|', mats(b)[:12])
print('scenes',a.get('scenes'),b.get('scenes'))
pa,pb=prims(a),prims(b)
for x in pa: print('  A',x)
for x in pb: print('  B',x)
ma=[json.dumps(m,sort_keys=True) for m in a.get('materials',[])]; mb=[json.dumps(m,sort_keys=True) for m in b.get('materials',[])]
print('material defs identical:',ma==mb)
if ma!=mb:
  for x,y in zip(ma,mb):
    if x!=y: print('   A',x[:400],'\n   B',y[:400])

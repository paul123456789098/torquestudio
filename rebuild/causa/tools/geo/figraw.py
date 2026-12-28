import numpy as np,json,os,sys
os.makedirs('figraw',exist_ok=True); man={}
items=[('figs/'+f) for f in sorted(os.listdir('figs')) if f.endswith('.npz')]+['out/%s.npz'%k for k in sys.argv[1:]]
for f in items:
    k=os.path.basename(f)[:-4]; d=np.load(f); d['V'].astype(np.float32).tofile(f'figraw/{k}.v'); np.hstack([d['N'],d['A']]).astype(np.float32).tofile(f'figraw/{k}.a'); d['F'].astype(np.uint32).tofile(f'figraw/{k}.i'); man[k]={'t':int(d['T'])}
json.dump(man,open('figraw/man.json','w'))

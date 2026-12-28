"""npz -> raw typed buffers grouped by material, with ray traced ambient occlusion per vertex"""
import numpy as np,json,glob,os,sys
src=sys.argv[1] if len(sys.argv)>1 else '../assets/mesh';dst=sys.argv[2] if len(sys.argv)>2 else '../web/raw';os.makedirs(dst,exist_ok=True)
man={}
for f in sorted(glob.glob(src+'/*.npz')):
    k=os.path.basename(f)[:-4];d=np.load(f);P,N,G,A,I=d['P'],d['N'],d['G'],d['A'],d['I']
    ao=d['AO'] if 'AO' in d else np.ones(len(P),np.float32)
    g=G[I[:,0]];o=np.argsort(g,kind='stable');I=I[o]
    P.astype('<f4').tofile(f'{dst}/{k}.p');N.astype('<f4').tofile(f'{dst}/{k}.n');np.c_[ao,A[:,0],G.astype(np.float32)].astype('<f4').tofile(f'{dst}/{k}.a');I.astype('<u4').tofile(f'{dst}/{k}.i')
    man[k]={'v':len(P),'i':int(I.size)}
json.dump(man,open(dst+'/raw.json','w'))
print(sum(m['v'] for m in man.values()),'verts',sum(m['i'] for m in man.values())//3,'tris')

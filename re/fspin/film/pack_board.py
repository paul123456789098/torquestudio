"""shutter, beam, one board, its shadow. pack_board.py <src> <tag> [q]"""
import sys; import pack_still as PS; from pack_still import *
A,tag=sys.argv[1:3]; q=int(sys.argv[3]) if len(sys.argv)>3 else 70; PS.tag=tag; J=json.load(open(A+'_j.json')); R=dict(J); R['lay']={}
COL.update(W=(1.,.95,.88),T=(.93,.965,1.),K=(.90,.94,1.)); G=['W','R','T','K']
al=lambda f:pyoidn.denoise(np.repeat(np.clip(layers(A+f)['Combined'][:,:,3:4],0,1),3,2).copy(),quality='high')[:,:,0]
R['lay']['b']=layer(cleaned(A+'_wall.exr'),G,'b',q); R['lay']['m']=layer(cleaned(A+'_beam.exr'),G,'m',q,alpha=al('_beam.exr')); R['lay']['d']=layer(cleaned(A+'_bd.exr'),G,'d',q,alpha=al('_bd.exr')); R['lay']['w']=layer(cleaned(A+'_bw.exr'),G,'w',q-6)
X,Y=cleaned(A+'_bsh.exr'),cleaned(A+'_bno.exr'); o=[]
for g in('W','R','T'): a=np.maximum(X[g].max(2),0); b=np.maximum(Y[g].max(2),1e-5); o.append(np.clip(a/b,0,1.))
add('sh',sv(np.stack(o,-1),tag+'_sh',72,True)); json.dump(R,open(OUT+tag+'.json','w')); print({k:round(v/1e3) for k,v in tot.items()},'KB, total',round(sum(tot.values())/1e6,2),'MB')

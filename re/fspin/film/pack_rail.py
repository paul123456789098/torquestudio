"""the guard rail -> one sprite, grey per lamp, with a tint and an edge. pack_rail.py <src> <tag>"""
import sys; import pack_still as PS; from pack_still import *
A,tag=sys.argv[1:3]; PS.tag=tag; J=json.load(open(A+'_j.json')); B=cleaned(A+'.exr'); G=[g for g in B if g!='_z']; R=layer(B,G,'r',int(sys.argv[3]) if len(sys.argv)>3 else 72,alpha=alpha_of(A+'.exr'),ts=.6); R['box']=J['box']; json.dump(R,open(OUT+tag+'.json','w')); print({k:round(v/1e3) for k,v in tot.items()},'KB',{g:R['g'][g] for g in R['g']})

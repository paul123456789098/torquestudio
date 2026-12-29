# the second cut: every shot from the best complete set of frames there is -> reels. python3 pack2.py [A B ...]
import sys,os,glob,shutil; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import encode,layers
R='/home/claude/film/'; NEED=dict(A=range(0,96,2),B=range(0,64,2),C=[0,6,12,18,24,30,35],D=range(29),H=range(0,48,2),CF=range(1,7),Q=range(2),S=range(2),X=[1,2,3],E=range(0,90,2),P=range(0,90,2),K=range(0,90,2),G=range(11))
CRF=dict(A=24,B=23,C=21,D=22,H=25,CF=20,Q=20,S=18,X=18); FLOW=dict(A='dis',B='dis',C='dis',H='plane')
def have(d,s): return all(os.path.exists(f'{d}/{s}/{s}_{i:03d}.exr') for i in NEED[s])
def best(*s):
    for d in (R+'mac',R+'two'):
        if all(have(d,k) for k in s): return d
if __name__=='__main__':
    for s in sys.argv[1:] or ['Q','S','CF','D','H','X','B','C','E','A','A1']:
        if s=='A1':
            p=[d for d in (R+'mac/hi',R+'two/hi') if os.path.exists(d+'/A_056.exr')]
            if p: encode.make('A',p[0],crf=20,name='A1',flow=None); print('A1 from',p[0])
            continue
        if s=='E':
            d=best('E','P','K')
            if not d: print('E not yet'); continue
            c='/tmp/film/lay_%s/'%d.split('/')[-1]; layers.flight(d+'/',list(NEED['E']),'E',24 if 'mac' in d else 22,30 if 'mac' in d else 28,cache=c); print('E from',d); continue
        d=best(s)
        if not d: print(s,'not yet'); continue
        if s=='X': encode.LOOK['X']=dict(encode.LOOK['E'])
        encode.reel(s,d+'/'+s,crf=CRF[s],key=8,flow=FLOW.get(s),ids=list(NEED[s])); print(s,'from',d,flush=True)

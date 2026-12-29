# distances of the moves once more, encoded finer: clean silhouettes need clean distances. zonly.py crf MV..
import sys,os,json,time; crf=int(sys.argv[1]); MVS=sys.argv[2:]; sys.argv=['mk.py','real','none']
exec(open('/home/claude/work/film/mk.py').read().split("\nXS=")[0])
def calm_drops(z,q):
    """drops of rain on the glass are not things of their own: they go with the pane"""
    c=cv2.morphologyEx(np.minimum(z,250),cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(q,q))); return np.where((c-z>0)&(c-z<.42),c,z).astype(np.float32)
KQ=dict(MT=9,RM=9)
for k in MVS:
    t=time.time(); M=C['mv'][k]; n=len(M); U=C['u'][k]; Z=[]
    for i in range(n):
        N_=FN[k[0]]+(FN[k[1]]-FN[k[0]])*U[i]; z=calm_drops(dist(k,i),KQ.get(k,5)); Z.append(enc.mono(np.clip((np.log2(np.clip(soft(pool(z,DW,DH,1),M[i]['mm'],M[i]['focus'],N_),.25,220))+2)/9.8,0,1)))
    c=enc.av1(Z,crf,gop=GOP,cpu=3); f=R+'%s_z.obu'%k; open(f,'wb').write(b''.join(c)); F=json.load(open(R+'film.json')); F['mv'][k]['z'].update(sizes=[len(x) for x in c]); json.dump(F,open(R+'film.json','w'),separators=(',',':')); print(k,n,'z %.0f KB'%(sum(map(len,c))/1e3),'%.0fs'%(time.time()-t),flush=True)

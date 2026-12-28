"""glb + ao -> quantised streams for the page. pos u16x3 + curvature u16, normal oct i16x2, ao u8x4 = 16 bytes"""
import sys,os,json,numpy as np
S='/home/claude/work/stage/'; sys.path.insert(0,S); from glb import read
A=np.load(S+'ao.npz'); O='/home/claude/work/site/tools/geo_raw/'; os.makedirs(O,exist_ok=True); meta={}
def oct(n):
    n=n/np.linalg.norm(n,axis=1,keepdims=True).clip(1e-9); p=n[:,:2]/np.abs(n).sum(1,keepdims=True); f=(1-np.abs(p[:,::-1]))*np.where(p>=0,1,-1); return np.where(n[:,2:]<0,f,p)
for n in('rim','nut','axle','disc','bell','bobbins','caliper','plate','lamp'):
    a=read(S+f'lo_{n}.glb')[0]; v,nn,f,c=a[1],a[2],a[3],a[4][:,0]; lo=v.min(0); hi=v.max(0); ex=(hi-lo).max()
    r=np.zeros(len(v),np.dtype([('p','<u2',4),('n','<i2',2),('a','u1',4)])); r['p'][:,:3]=np.round((v-lo)/ex*8191); r['p'][:,3]=np.round(np.clip(c,0,1)*63); r['n']=np.round(oct(nn)*1023)
    r['a'][:,0]=np.round(np.clip(A[n+'_0'],0,1)*63); r['a'][:,1]=np.round(np.clip(A[n+'_1'] if n+'_1' in A.files else A[n+'_0'],0,1)*63)
    r.tofile(O+n+'.v'); f.astype('<u4').tofile(O+n+'.i'); meta[n]=dict(lo=lo.tolist(),ex=float(ex),nv=len(v),ni=int(f.size)); print(n,len(v),f.shape[0])
json.dump(meta,open(O+'meta.json','w'))
p=np.load('/home/claude/work/bk/tyre_profile.npy'); print('profile',p.shape)

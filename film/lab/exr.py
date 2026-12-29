# plain reader for the scanline EXR files that Blender writes (none, ZIPS, ZIP, DWA are not all needed: we write ZIP). returns {channel: array}, top row first
import numpy as np, struct, zlib
def read(fn):
    b=open(fn,'rb').read(); assert struct.unpack('<I',b[:4])[0]==20000630; ver=struct.unpack('<I',b[4:8])[0]; multi=bool(ver&0x1000); p=8; heads=[]
    def cstr(p):
        e=b.index(b'\0',p); return b[p:e].decode('latin1'),e+1
    while True:
        h={}
        if b[p]==0: p+=1; break
        while b[p]!=0:
            n,p=cstr(p); t,p=cstr(p); s=struct.unpack('<i',b[p:p+4])[0]; p+=4; h[n]=(t,b[p:p+s]); p+=s
        p+=1; heads.append(h)
        if not multi: break
    out={}; info=[]
    for h in heads:
        ch=[]; q=h['channels'][1]; i=0
        while q[i]!=0:
            e=q.index(b'\0',i); n=q[i:e].decode('latin1'); i=e+1; ty=struct.unpack('<i',q[i:i+4])[0]; i+=16; ch.append((n,ty))
        x0,y0,x1,y1=struct.unpack('<4i',h['dataWindow'][1]); W,H=x1-x0+1,y1-y0+1; comp=h['compression'][1][0]
        if comp>3: return lib(fn)   # the lighter kind that the Mac writes
        bl={0:1,1:1,2:1,3:16}[comp]; nc=(H+bl-1)//bl; info.append((ch,W,H,y0,comp,bl,nc)); 
    offs=[]
    for f in info: offs.append(struct.unpack('<%dQ'%f[6],b[p:p+8*f[6]])); p+=8*f[6]
    for (ch,W,H,y0,comp,bl,nc),of in zip(info,offs):
        sz=[{0:4,1:2,2:4}[t] for _,t in ch]; row=W*sum(sz); arr=[np.zeros((H,W),{0:np.uint32,1:np.float16,2:np.float32}[t]) for _,t in ch]
        for o in of:
            o2=o+(4 if multi else 0); y,n=struct.unpack('<ii',b[o2:o2+8]); d=b[o2+8:o2+8+n]; k=min(bl,H-(y-y0)); need=row*k
            if comp in(2,3) and n<need:
                a=np.frombuffer(zlib.decompress(d),np.uint8).astype(np.int32); a[1:]-=128; a=np.cumsum(a).astype(np.uint8); hlf=(len(a)+1)//2; z=np.empty_like(a); z[0::2]=a[:hlf]; z[1::2]=a[hlf:]; d=z.tobytes()
            a=np.frombuffer(d,np.uint8).reshape(k,row); c=0
            for A,s in zip(arr,sz): A[y-y0:y-y0+k]=np.frombuffer(a[:,c:c+W*s].tobytes(),A.dtype).reshape(k,W); c+=W*s
        for (n,_),A in zip(ch,arr): out[n]=A
    return out
def lib(fn):
    import OpenEXR
    out={}
    with OpenEXR.File(fn,separate_channels=True) as f:
        for p in f.parts:
            for n,c in p.channels.items(): out[n]=np.array(c.pixels)
    return out
def rgb(d,name):
    ks=[k for k in d if k.rsplit('.',1)[0].endswith(name)]; pre=ks[0].rsplit('.',1)[0]; c=[k.rsplit('.',1)[1] for k in ks]; o='RGB' if 'R' in c else 'XYZ' if 'X' in c else None
    return np.stack([d[pre+'.'+k] for k in o],-1).astype(np.float32) if o else d[ks[0]].astype(np.float32)

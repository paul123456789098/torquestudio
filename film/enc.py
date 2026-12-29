# frames -> developed film + motion -> one small file per take
# enc.py shot [crf] [mcrf]     reads exr/<shot>/f####.exr, writes ../assets/t_<shot>.bin
import sys,os,json,struct,subprocess,glob,time,numpy as np,cv2; import post
H=os.path.dirname(os.path.abspath(__file__)); LOOK=dict(exit=dict(exp=2.1,bloom=.08,con=1.5),drop=dict(exp=3.5,bloom=.06,con=1.42),fall=dict(exp=1.9,bloom=.05,con=1.42))
GOP=12; TW,TH=640,360; PW=1.5
def x264(frames,w,h,crf,out,gray=False,preset='veryslow',g=GOP):
    """frames: iterator of uint8 arrays. returns the packets in decoding order: (display number, key, bytes)"""
    cmd=['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','gray' if gray else 'rgb24','-s',f'{w}x{h}','-r','25','-i','-','-an','-vf','scale=in_range=full:out_range=tv:out_color_matrix=bt709' if not gray else 'scale=in_range=full:out_range=tv','-c:v','libx264','-preset',preset,'-crf',str(crf),'-pix_fmt','yuv420p','-profile:v','high','-x264-params',f'keyint={g}:min-keyint={g}:scenecut=0:bframes=2:b-pyramid=none:aq-mode=3:aq-strength=1.0:aud=1:repeat-headers=1:open-gop=0:ref=4'+(':deblock=1,1' if gray else ':deblock=-1,-1:psy-rd=0.7,0.0'),'-color_range','tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-f','h264',out]
    p=subprocess.Popen(cmd,stdin=subprocess.PIPE)
    for f in frames: p.stdin.write(f.tobytes())
    p.stdin.close(); p.wait(); d=open(out,'rb').read(); r=subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','frame=pict_type,pkt_size','-of','csv=p=0',out],capture_output=True,text=True).stdout.split()
    pk=subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','packet=pts,flags,size','-of','csv=p=0',out],capture_output=True,text=True).stdout.split(); return d,pk
def split(d):
    """access units by their delimiters"""
    a=[];i=0; b=np.frombuffer(d,np.uint8); z=np.flatnonzero((b[:-4]==0)&(b[1:-3]==0)&(b[2:-2]==0)&(b[3:-1]==1)&((b[4:]&31)==9)); a=list(z)+[len(d)]; return [d[a[k]:a[k+1]] for k in range(len(a)-1)]
def order(aus,g):
    """display number of every unit: inside a closed group from the picture order in the slice header"""
    out=[]
    for k,u in enumerate(aus):
        out.append(poc(u))
    disp=[];base=0;grp=[]
    def close():
        nonlocal base
        s=sorted(range(len(grp)),key=lambda i:grp[i]); r=[0]*len(grp)
        for n,i in enumerate(s): r[i]=base+n
        disp.extend(r); base+=len(grp)
    for k,(key,p) in enumerate(out):
        if key and grp: close(); grp=[]
        grp.append(p)
    if grp: close()
    return disp,[o[0] for o in out]
class Bits:
    def __init__(s,b): s.b=bytes(b).replace(b'\x00\x00\x03',b'\x00\x00'); s.p=0
    def u(s,n):
        v=0
        for _ in range(n): v=v<<1|(s.b[s.p>>3]>>(7-(s.p&7))&1); s.p+=1
        return v
    def ue(s):
        z=0
        while s.u(1)==0: z+=1
        return (1<<z)-1+s.u(z) if z else 0
SPS={}
def nals(u):
    b=np.frombuffer(u,np.uint8); z=np.flatnonzero((b[:-3]==0)&(b[1:-2]==0)&(b[2:-1]==1)); e=list(z)+[len(u)]; return [u[e[i]+3:e[i+1]] for i in range(len(z))]
def poc(u):
    """(is key, picture order count) of an access unit"""
    for n in nals(u):
        t=n[0]&31
        if t==7:
            r=Bits(n[1:80]); pr=r.u(8); r.u(16); r.ue()
            if pr in(100,110,122,244): r.ue(); r.ue(); r.ue(); r.u(1); r.u(1)
            SPS['fn']=r.ue()+4; SPS['pt']=r.ue(); SPS['pl']=r.ue()+4 if SPS['pt']==0 else 0
        if t in(1,5):
            r=Bits(n[1:40]); r.ue(); r.ue(); r.ue(); r.u(SPS['fn']); 
            if t==5: r.ue()
            return t==5,(r.u(SPS['pl']) if SPS['pt']==0 else 0)
    raise ValueError
def pack(shot,at,color,motion,meta,out,extra=None,sn=0,g=GOP):
    """header length, json, bytes. for each stream: offsets of units in decoding order, their display numbers, keys"""
    blob=b''; h=dict(meta); 
    for nm,d in(('c',color),('m',motion),('s',extra)):
        if d is None: continue
        au=split(d); disp,key=order(au,g); o=[];
        for a in au: o.append(len(blob)); blob+=a
        o.append(len(blob)); h[nm]=dict(o=o,d=disp,k=[i for i,k in enumerate(key) if k]); assert sorted(disp)==list(range(sn if nm=='s' else len(at))),(nm,len(disp),len(at))
    h['at']=at; j=json.dumps(h,separators=(',',':')).encode(); open(out,'wb').write(struct.pack('<I',len(j))+j+blob); return len(blob)
def tiles(fA,gB,zA,zB,fm):
    c=lambda f:np.clip((np.sign(f)*np.abs(f/fm)**(1/PW)*.5+.5)*255+.5,0,255).astype(np.uint8); far=max(1e-3,np.percentile(zA,99.5)); z=lambda v:np.clip(255*(1-near(v)),0,255).astype(np.uint8)
    lo=max(1e-3,min(zA.min(),zB.min())); near=lambda v:np.clip(np.log(np.clip(v,lo,lo*8)/lo)/np.log(8),0,1)
    return np.vstack([np.hstack([c(fA[...,0]),c(fA[...,1])]),np.hstack([c(gB[...,0]),c(gB[...,1])]),np.hstack([z(zA),z(zB)])]),lo
def main(shot,crf=20,mcrf=13,src=None,W=1920,Hh=1080,flow=True,keep=False,fmin=0.):
    src=src or os.path.join(H,'exr',shot); fs=sorted(glob.glob(os.path.join(src,'f*.exr'))); ids=[int(os.path.basename(f)[1:5]) for f in fs]; print(shot,len(ids),'frames'); lk=LOOK[shot]; t=time.time()
    def dev():
        for f in fs:
            x=post.load(f)
            if x.shape[1]!=W: x=cv2.resize(x,(W,Hh),interpolation=cv2.INTER_CUBIC)
            y=post.film(post.lens(x,lk['exp'],bloom=lk['bloom']),con=lk['con']); yield (y*255+.5).astype(np.uint8)
    c=open(f'/tmp/{shot}_c.h264','rb').read() if keep else x264(dev(),W,Hh,crf,f'/tmp/{shot}_c.h264')[0]; print('colour',len(c)/1e3,'KB',round(len(c)/len(ids)/1e3,1),'a frame',round(time.time()-t)); meta=dict(n=len(ids),w=W,h=Hh,tw=TW,th=TH,pw=PW,g=GOP); m=None
    if flow and len(ids)>1:
        from flow import Flow; pl=[p for p in json.load(open(os.path.join(H,'plan.json'))) if p['name']==dict(drop='drop3').get(shot,shot)][0]; pl['spp']=1; mod=__import__(pl['module']); sh=mod.Shot(pl,False)
        if shot in('exit','fall'): S=pl['s' if shot=='exit' else 'u']; g0=sh.set; at=lambda f:float(np.interp(f,range(len(S)),S)); sh.set=lambda f:g0(at(f))
        fl=Flow(sh,TW,TH); fm=[];lo=[]; T=[]
        for a,b in zip(ids[:-1],ids[1:]):
            if shot=='drop' and a<96: fm.append(4.08); lo.append(1.); T.append(np.vstack([np.full((TH*2,TW*2),128,np.uint8),np.zeros((TH,TW*2),np.uint8)])); continue      # the rain is shown picture by picture
            h=(a+b)/2; f,zA,_=fl.go(a,h); g,zB,_=fl.go(b,h)      # where things are half-way counts: that is where the eye would catch a mistake
            if shot=='exit': f=sh.belt_flow(fl,a,h,f,at); g=sh.belt_flow(fl,b,h,g,at)
            f=f*2; g=g*2
            R=dict(exit=9).get(shot,4); f,zA=fl.spread(f,zA,a,R); g,zB=fl.spread(g,zB,b,R)
            for q in(f,g): bad=np.abs(q).max(-1)>420; q[bad]=0
            k=float(max(4.,fmin/1.02,np.percentile(np.abs(f),99.95),np.percentile(np.abs(g),99.95))); fm.append(round(k*1.02,2)); t6,l=tiles(f,g,np.minimum(zA,1e6),np.minimum(zB,1e6),fm[-1]); lo.append(round(l,3)); T.append(t6)
        T.append(T[-1]*0+128); fm.append(1.);lo.append(1.); np.savez(f'/tmp/{shot}_tiles.npz',T=np.stack(T),fm=np.array(fm)); m,_=x264(iter(T),TW*2,TH*3,mcrf,f'/tmp/{shot}_m.h264',gray=True); meta['fm']=fm; print('motion',len(m)/1e3,'KB',round(len(m)/len(ids)/1e3,1),'a frame',round(time.time()-t))
    if shot=='drop': meta['snap']=ids.index(96)
    if shot=='fall': meta['lag']=lag()
    if shot in('exit','fall'): meta['x']=1
    ex=None;sn=0
    if shot=='drop':
        s0,co,A=glass(ids); sn=len(A); ex,_=x264(iter(A),A[0].shape[1],A[0].shape[0],20,f'/tmp/{shot}_s.h264',gray=True); meta.update(s0=s0,sn=sn,sw=A[0].shape[1],sh=A[0].shape[0],hc=co); print('glass',s0,sn,len(ex)/1e3,'KB')
    out=os.path.join(H,'..','assets',f't_{shot}.bin'); n=pack(shot,[S[i] for i in ids] if shot in('exit','fall') and flow else ids,c,m,meta,out,ex,sn); print(out,round(os.path.getsize(out)/1e6,2),'MB')
def glass(ids):
    """where the glass shows her: a smooth formula for the place in her film and a small picture of how much of it is seen"""
    co=[];A=[];s0=None
    for k,f in enumerate(ids):
        q=os.path.join(H,'exr','drop_st',f'f{f:04d}.exr')
        if f<114 or not os.path.exists(q): assert s0 is None or f<114,f; continue
        x=post.load(q); a=x[...,2]; h,w=a.shape
        if s0 is None: s0=k
        Y,X=np.mgrid[0:h,0:w]; X=(X+.5)/w*2-1; Y=(Y+.5)/h*2-1; m=a>.021
        if m.sum()<400: co.append(None); A.append(np.zeros((h,w),np.uint8)); continue
        u=495/1920+1080/1920*(1-x[...,0][m]/a[m]); v=1-x[...,1][m]/a[m]; B=np.stack([X[m]**i*Y[m]**j for i in range(4) for j in range(4-i)],-1); r=1e-3*np.eye(10)*m.sum()/1e3; r[0,0]=0
        co.append([round(float(c),5) for t in(u,v) for c in np.linalg.solve(B.T@B+r*0+1e-9*np.eye(10),B.T@t)]); A.append((np.clip(cv2.GaussianBlur(a,(0,0),1.1)/.0355,0,1)*255).astype(np.uint8))
    n=next(i for i,c in enumerate(co) if c); co=[c or co[n] for c in co]; return s0,co,A
def lag():
    import fall; return [round(float(r['lag']),3) for r in fall.layout()]
def turn(crf=21,mcrf=14,pre='turn_',a=None,W=1600,Hh=900,g=7,flow=False):
    """six frames on the turning plate, one after another in one file. every frame has the same row of angles"""
    import turn as T; from flow import Flow; t=time.time(); rows=[]; 
    for n in T.X.ORDER: rows.append(sorted(int(os.path.basename(f)[1:5]) for f in glob.glob(os.path.join(H,'exr',pre+n,'f*.exr'))))
    ids=sorted(set(rows[0]).intersection(*rows[1:])); a=a or [round(float(x),2) for x in np.arange(-100,100.1,5)]; A=[a[i] for i in ids]; per=len(ids); print('turn',per,A)
    def dev():
        for n in T.X.ORDER:
            for i in ids:
                x=post.load(os.path.join(H,'exr',pre+n,f'f{i:04d}.exr')); x=cv2.resize(x,(W,Hh),interpolation=cv2.INTER_CUBIC) if x.shape[1]!=W else x; y=post.film(post.lens(x,1.9,bloom=.07),con=1.4); yield (y*255+.5).astype(np.uint8)
    c,_=x264(dev(),W,Hh,crf,'/tmp/turn_c.h264',g=g); print('colour',len(c)/1e3,'KB',round(len(c)/per/6e3,1),round(time.time()-t)); Q=[];fm=[]; out=os.path.join(H,'..','assets','t_turn.bin')
    if not flow:      # the page works out what lies between two pictures from the shape of the frame
        pack('turn',list(range(per*6)),c,None,dict(n=per*6,w=W,h=Hh,g=g,a=A,per=per),out,g=g); print(out,round(os.path.getsize(out)/1e6,2),'MB'); return
    for n in T.X.ORDER:
        sh=T.Shot(dict(id=n,w=W,h=Hh,spp=1,a=a),False); fl=Flow(sh,TW,TH)
        for x,y in zip(ids[:-1],ids[1:]):
            f,zA,_=fl.go(x,y); q,zB,_=fl.go(y,x)
            for r in(f,q): r[np.abs(r).max(-1)>420]=0
            k=float(max(4.,np.percentile(np.abs(f),99.95),np.percentile(np.abs(q),99.95))); fm.append(round(k*1.02,2)); Q.append(tiles(f,q,np.minimum(zA,1e6),np.minimum(zB,1e6),fm[-1])[0])
        Q.append(Q[-1]*0+128); fm.append(1.)
    fm=[round(v*W/1920,2) for v in fm]      # the motion is kept in pixels of a 1920 picture
    m,_=x264(iter(Q),TW*2,TH*3,mcrf,'/tmp/turn_m.h264',gray=True,g=g); print('motion',len(m)/1e3,'KB',round(time.time()-t)); out=os.path.join(H,'..','assets','t_turn.bin')
    pack('turn',list(range(per*6)),c,m,dict(n=per*6,w=W,h=Hh,tw=TW,th=TH,pw=PW,g=g,fm=fm,a=A,per=per),out,g=g); print(out,round(os.path.getsize(out)/1e6,2),'MB')
if __name__=='__main__' and sys.argv[1]=='turn': turn(*[int(v) for v in sys.argv[2:4]],**(dict(pre='turnpx_',a=list(range(-100,101,25)),g=9) if len(sys.argv)>4 else {}))
elif __name__=='__main__': main(sys.argv[1],*[float(v) if '.' in v else int(v) for v in sys.argv[2:4]],src=sys.argv[4] if len(sys.argv)>4 else None)

# enc.py name crf gop frames... : graded frames -> av1 (10 bit) -> plain chunks with an index, no container
import sys,subprocess,struct,json,os,glob
def ivf(p):
    b=open(p,'rb').read(); o=32; out=[]
    while o<len(b): n,=struct.unpack('<I',b[o:o+4]); out.append(b[o+12:o+12+n]); o+=12+n
    return out
def enc(name,files,crf=26,gop=10,w=1920,h=1050,preset=4,fps=24,out='/home/claude/w2/media'):
    lst='/tmp/%s.txt'%name; open(lst,'w').write(''.join(f"file '{os.path.abspath(f)}'\nduration {1/fps}\n" for f in files)); iv='/tmp/%s.ivf'%name
    vf=f'scale={w}:{h}:flags=lanczos:in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p10le'
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',lst,'-vf',vf,'-r',str(fps),'-frames:v',str(len(files)),'-c:v','libsvtav1','-preset',str(preset),'-crf',str(crf),'-g',str(gop),'-svtav1-params','tune=0:enable-overlays=0:scd=0:film-grain=0:enable-qm=1:qm-min=2','-color_primaries','bt709','-color_trc','iec61966-2-1','-colorspace','bt709',iv],check=True)
    ch=ivf(iv); assert len(ch)==len(files),(len(ch),len(files)); open(f'{out}/{name}.av1','wb').write(b''.join(ch)); m=dict(w=w,h=h,n=len(ch),gop=gop,codec='av01.0.09M.10',len=[len(c) for c in ch]); json.dump(m,open(f'{out}/{name}.json','w')); print(name,len(ch),'frames',sum(m['len'])//1024,'KB',round(sum(m['len'])/len(ch)/1024,1),'KB a frame'); return m
if __name__=='__main__': enc(sys.argv[1],sys.argv[4:],int(sys.argv[2]),int(sys.argv[3]))

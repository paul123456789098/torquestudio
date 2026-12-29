# developed frames -> av1. enc.py name crf preset gop [out]
import sys,subprocess,numpy as np,glob,os
n,crf,pre,gop=sys.argv[1],sys.argv[2],sys.argv[3],sys.argv[4]; out=sys.argv[5] if len(sys.argv)>5 else 'enc/%s.ivf'%n; SZ=os.environ.get('SZ','1920x1048')
F=sorted(glob.glob('lab/%s/*.npy'%n)); 
sel=os.environ.get('FRAMES'); F=[F[int(i)] for i in sel.split(',')] if sel else F
if n.startswith('pt_'): # phones: h264, one packet per picture in the same simple box as the other film
    import struct; p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb48le','-s',SZ,'-r','24','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int,format=yuv420p','-c:v','libx264','-profile:v','high','-level','5.0','-preset',pre,'-crf',crf,'-g',gop,'-keyint_min',gop,'-bf','0','-sc_threshold','0','-x264-params','aud=1:repeat-headers=1:aq-mode=3:psy-rd=0.8,0.05','-color_primaries','bt709','-color_trc','iec61966-2-1','-colorspace','bt709','-color_range','tv','-bsf:v','filter_units=remove_types=6','-f','h264',out+'.264'],stdin=subprocess.PIPE)
    for f in F: p.stdin.write(np.load(f).tobytes())
    p.stdin.close(); p.wait(); b=open(out+'.264','rb').read(); P=[]; i=b.find(b'\0\0\0\1\x09')
    while i>=0: P.append(i); i=b.find(b'\0\0\0\1\x09',i+5)
    P.append(len(b)); o=b'DKIF'+struct.pack('<HH',0,32)+b'H264'+bytes(20)
    for a,c in zip(P,P[1:]): o+=struct.pack('<IQ',c-a,0)+b[a:c]
    open(out,'wb').write(o); os.remove(out+'.264'); assert len(P)-1==len(F),(len(P)-1,len(F)); print(n,len(F),'frames',len(o)//1024,'KB',round(len(o)/len(F)/1024,1),'per frame'); sys.exit()
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb48le','-s',SZ,'-r','24','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int,format=yuv420p10le','-c:v','libsvtav1','-preset',pre,'-crf',crf,'-g',gop,'-svtav1-params','tune=0:enable-overlays=0:scd=0:film-grain=0:lookahead=0','-color_primaries','bt709','-color_trc','iec61966-2-1','-colorspace','bt709','-color_range','tv',out],stdin=subprocess.PIPE)
for f in F: p.stdin.write(np.load(f).tobytes())
p.stdin.close(); p.wait(); print(n,len(F),'frames',os.path.getsize(out)//1024,'KB',round(os.path.getsize(out)/len(F)/1024,1),'per frame')

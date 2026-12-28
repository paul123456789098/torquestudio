# developed frames -> av1. enc.py name crf preset gop [out]
import sys,subprocess,numpy as np,glob,os
n,crf,pre,gop=sys.argv[1],sys.argv[2],sys.argv[3],sys.argv[4]; out=sys.argv[5] if len(sys.argv)>5 else 'enc/%s.ivf'%n
F=sorted(glob.glob('lab/%s/*.npy'%n)); 
sel=os.environ.get('FRAMES'); F=[F[int(i)] for i in sel.split(',')] if sel else F
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb48le','-s','1920x1048','-r','24','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int,format=yuv420p10le','-c:v','libsvtav1','-preset',pre,'-crf',crf,'-g',gop,'-svtav1-params','tune=0:enable-overlays=0:scd=0:film-grain=0:lookahead=0','-color_primaries','bt709','-color_trc','iec61966-2-1','-colorspace','bt709','-color_range','tv',out],stdin=subprocess.PIPE)
for f in F: p.stdin.write(np.load(f).tobytes())
p.stdin.close(); p.wait(); print(n,len(F),'frames',os.path.getsize(out)//1024,'KB',round(os.path.getsize(out)/len(F)/1024,1),'per frame')

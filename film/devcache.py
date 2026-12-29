# the developed pictures of a take kept without loss, so that different packings can be tried
import sys,glob,os,subprocess,numpy as np,cv2,post,enc
shot=sys.argv[1]; src=sys.argv[2]; lk=enc.LOOK[shot]; p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','25','-i','-','-c:v','ffv1','-level','3','-pix_fmt','bgr0',f'/tmp/{shot}_dev.mkv'],stdin=subprocess.PIPE)
for f in sorted(glob.glob(os.path.join(src,'f*.exr'))):
    x=post.load(f); y=post.film(post.lens(x,lk['exp'],bloom=lk['bloom']),con=lk['con']); p.stdin.write((y*255+.5).astype(np.uint8).tobytes())
p.stdin.close(); p.wait(); print(os.path.getsize(f'/tmp/{shot}_dev.mkv')/1e6,'MB')

# frames that came back from the servers -> reels. python3 pack_all.py frames_dir
import sys,os,glob; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import encode
d=sys.argv[1]
for s in 'ABCDEFGHZ':
    if glob.glob(f'{d}/{s}/{s}_*.exr'): encode.make(s,f'{d}/{s}')

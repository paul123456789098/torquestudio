# python3 aomerge.py <dir> : puts the re-baked occlusion (looked for on both sides of every face) into the packed roughness map
import sys, glob, os
from PIL import Image, ImageChops
D = sys.argv[1]
for f in sorted(glob.glob(D+'/*_ao.png')):
    n = f[:-7]; o = Image.open(n+'_o.png').convert('RGB'); r, g, b = o.split(); a, c, _ = Image.open(f).convert('RGB').split(); m = ImageChops.lighter(a, c).resize(o.size, Image.LANCZOS); os.unlink(n+'_o.png'); Image.merge('RGB', (m, g, b)).save(n+'_o.png'); print(os.path.basename(n), o.size)

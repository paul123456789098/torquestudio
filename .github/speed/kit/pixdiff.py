#!/usr/bin/env python3
# Two folders of screenshots with the same file names: per file, the share of pixels that differ by more than a threshold,
# the largest difference and where it is.   python3 pixdiff.py <folder a> <folder b> [threshold=12]
# Only meaningful for frames made deterministic first (see references/visual-parity.md).
import sys, os
from PIL import Image, ImageChops
a, b = sys.argv[1:3]; thr = int(sys.argv[3]) if len(sys.argv) > 3 else 12; bad = 0
for f in sorted(os.listdir(a)):
    if not f.lower().endswith(('.png', '.jpg', '.jpeg', '.webp')): continue
    if not os.path.exists(os.path.join(b, f)): print(f, 'MISSING in', b); bad += 1; continue
    x = Image.open(os.path.join(a, f)).convert('RGB'); y = Image.open(os.path.join(b, f)).convert('RGB')
    if x.size != y.size: print(f, 'SIZE', x.size, y.size); bad += 1; continue
    d = ImageChops.difference(x, y).convert('L'); h = d.histogram(); n = x.size[0] * x.size[1]
    share = sum(h[thr + 1:]) / n * 100; mx = max(i for i, v in enumerate(h) if v); box = d.point(lambda v: 255 if v > thr else 0).getbbox()
    if share > 0: bad += 1
    print(f.ljust(40), '%.3f%% over %d' % (share, thr), 'max', mx, 'box', box)
print('files with differences:', bad)

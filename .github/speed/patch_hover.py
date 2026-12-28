#!/usr/bin/env python3
"""Buttons inside the cards that lean after the pointer (home, iGaming, SaaS; 28.12.2026). Run once from the repo root, after all other patches.
The price cards are real 3D (transform-style: preserve-3d). A button under the pointer gets scale(1.05), so it becomes a sheet of its own lying exactly in the plane of the
card. Which of the two is in front was decided by rounding, and while the card leaned the answer changed from frame to frame: the button lost and caught the pointer
over 300 times in some seconds (counted in the owner's Chrome, live version) and its light went on and off. Older than all speed work.
The buttons now lie 2 px above the card. Seen from 1100 px away that is 0.2% of size."""
import os, sys
ROOT = os.path.realpath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
C = ':is(.pr-card,.pr-every,.pr-site,.bk)'
CSS = ('<style id="spd-hover">/* speed: .github/speed/patch_hover.py */@media(hover:hover)and (pointer:fine)and (prefers-reduced-motion:no-preference){'
       + C + ' .btn{transform:translateZ(2px)}html.lgx-ready ' + C + ' .btn.lq-hot{transform:translateZ(2px) scale(1.05)!important}html.lgx-ready ' + C
       + ' .btn.lq-down{transform:translateZ(2px) scale(.95)!important}}</style>\n')
for f in ['index.html', 'design-for-igaming/index.html', 'design-for-saas/index.html']:
    p = os.path.join(ROOT, f)
    s = open(p, encoding='utf-8', newline='').read()
    assert 'spd-hover' not in s and s.count('</style>\n</head>') == 1, f
    open(p, 'w', encoding='utf-8', newline='').write(s.replace('</style>\n</head>', '</style>\n' + CSS + '</head>'))
    print(f)

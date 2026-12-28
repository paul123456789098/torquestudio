# hand painted names for sixteen boxes
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np, math, json
F = '/home/claude/re-domain/blend/fonts/'; T = ['Cash flow', 'Education|savings', 'Social Security|timing', 'Insurance|review', 'Drawdown|strategy', 'High-yield|savings', 'Retirement|planning', 'Real estate|decisions', 'Concentrated|stock', 'Tax-loss|harvesting', 'HSA|strategy', 'Refinance|analysis', 'Mega-backdoor|Roth', '529 plans', 'Charitable|giving', 'Debt|payoff']
for i, t in enumerate(T):
    W, H = 1560, 520; r = np.random.default_rng(i); im = Image.new('L', (W, H), 0); d = ImageDraw.Draw(im); L = t.split('|'); fs = 360 if len(L) == 1 else 252
    while True:
        f = ImageFont.truetype(F + ('ivyi.ttf' if i % 4 == 2 else 'ivy400.ttf'), fs); w = max(d.textlength(q, font=f) for q in L)
        if w < W * .97: break
        fs -= 6
    y = H / 2 + (fs * .30 if len(L) == 1 else -fs * .16)
    for q in L: d.text((W / 2, y), q, 255, f, anchor='ms', stroke_width=2, stroke_fill=255); y += fs * .92
    a = np.asarray(im).astype('f4'); import cv2
    yy, xx = np.mgrid[0:H, 0:W].astype('f4'); n = cv2.GaussianBlur(r.normal(size=(H, W)).astype('f4'), (0, 0), 26); n /= n.std(); m = cv2.GaussianBlur(r.normal(size=(H, W)).astype('f4'), (0, 0), 26); m /= m.std(); a = cv2.remap(a, xx + n * 1.5, yy + m * 1.5, cv2.INTER_CUBIC); g = cv2.GaussianBlur(r.normal(size=(H, W)).astype('f4'), (0, 0), 3.2, sigmaY=1.1); g /= g.std(); b = cv2.GaussianBlur(r.normal(size=(H, W)).astype('f4'), (0, 0), 40); b /= b.std(); a = a * np.clip(1.02 - .10 * np.clip(g, 0, 3) * (.4 + .6 * np.clip(b, 0, 2)), 0, 1); a = cv2.GaussianBlur(np.clip(a, 0, 255), (0, 0), 1.1); Image.fromarray(np.uint8(a)).save('/home/claude/film/tex/labels/%02d.png' % i)

# The same artwork drawn twice as fine, for the close-up bakes.
import prints as P, numpy as np
from PIL import Image as I0, ImageDraw as D0, ImageFont, ImageFilter as F0
K = 2
class Im:
    fromarray = staticmethod(I0.fromarray); open = staticmethod(I0.open); eval = staticmethod(I0.eval); BICUBIC = I0.BICUBIC
    @staticmethod
    def new(m, s, c=0): return I0.new(m, (s[0]*K, s[1]*K), c)
sc = lambda v: tuple(sc(x) for x in v) if isinstance(v, (tuple, list)) else v*K
class Dr:
    def __init__(s, im): s.d = D0.Draw(im)
    def text(s, xy, t, font=None, fill=None, anchor=None, features=None): s.d.text(sc(xy), t, font=font, fill=fill, anchor=anchor)
    def textlength(s, t, font=None): return s.d.textlength(t, font=font)/K
    def line(s, p, fill=None, width=1): s.d.line([sc(q) for q in p], fill=fill, width=max(1, round(width*K)))
    def rectangle(s, b, outline=None, width=1, fill=None): s.d.rectangle(sc(b), outline=outline, width=round(width*K), fill=fill)
    def rounded_rectangle(s, b, r, outline=None, width=1, fill=None): s.d.rounded_rectangle(sc(b), r*K, outline=outline, width=round(width*K), fill=fill)
    def ellipse(s, b, fill=None, outline=None): s.d.ellipse(sc(b), fill=fill, outline=outline)
    def polygon(s, p, fill=None): s.d.polygon([sc(q) for q in p], fill=fill)
class Dm: Draw = staticmethod(Dr)
class Fl: GaussianBlur = staticmethod(lambda r: F0.GaussianBlur(r*K))
P.Image, P.ImageDraw, P.ImageFilter = Im, Dm, Fl; P.F = lambda n, s: ImageFont.truetype(f'{P.H}/fonts/{n}.ttf', int(s*K))
if __name__ == '__main__':
    import sys; P.T = sys.argv[1]+'/'
    src = open(P.__file__).read(); a = src.index("    n=np.asarray(st)") if "    n=np.asarray(st)" in src else None
    ns = P.__dict__; body = src[src.index('def form():'):src.index('def badge():')].replace("rg.random((63,155))", "rg.random((63,155))").replace('.resize((620,248+2),Image.BICUBIC)', '.resize((1240,500),Image.BICUBIC)').replace('g=rg.random((250,620))', 'g=np.kron(rg.random((250,620)),np.ones((2,2)))').replace("im.paste(Image.new('RGB',st.size,(0,86,104)),(620,268)", "im.paste(I0_.new('RGB',st.size,(0,86,104)),(1240,536)").replace('im.paste(pl,(0,0),pl)', 'im.paste(pl,(0,0),pl)'); ns['I0_'] = I0; exec(body, ns); ns['form'](); ns['will'](); ns['badge']()

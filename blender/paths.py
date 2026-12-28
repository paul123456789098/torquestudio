"""Where things are. Everything generated goes to build/, which is not kept."""
import os
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(HERE); OUT=os.environ.get('SPIKO_OUT',os.path.join(ROOT,'build')); os.makedirs(OUT,exist_ok=True)
LOGO=os.path.join(ROOT,'fonts','logo.svg')
def font():
    """bold of the site typeface as ttf, taken from the built page"""
    p=os.path.join(OUT,'everett-bold.ttf')
    if not os.path.exists(p):
        import re,base64,io; from fontTools.ttLib import TTFont
        h=open(os.path.join(ROOT,'dist','index.html'),encoding='utf8').read(); m=re.search(r'font-family:Everett;font-weight:700;font-display:block;src:url\(data:font/woff2;base64,([A-Za-z0-9+/=]+)',h)
        f=TTFont(io.BytesIO(base64.b64decode(m.group(1)))); f.flavor=None; f.save(p)
    return p
def out(n): return os.path.join(OUT,n)

import glob,os
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
B=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../web/node_modules/')
def conv(src,dst,**ax):
    f=TTFont(src); f.flavor=None
    if ax and 'fvar' in f:
        tags=[a.axisTag for a in f['fvar'].axes]; f=instantiateVariableFont(f,{k:v for k,v in ax.items() if k in tags})
    f.save(dst)
conv(B+'@fontsource-variable/bodoni-moda/files/bodoni-moda-latin-standard-normal.woff2','bodoni600.ttf',wght=600,opsz=11)
conv(B+'@fontsource-variable/bodoni-moda/files/bodoni-moda-latin-standard-normal.woff2','bodoni500d.ttf',wght=500,opsz=28)
conv(B+'@fontsource/libre-caslon-display/files/libre-caslon-display-latin-400-normal.woff2','caslon.ttf')
conv(B+'@fontsource/abril-fatface/files/abril-fatface-latin-400-normal.woff2','abril.ttf')
conv(B+'@fontsource-variable/playfair-display/files/playfair-display-latin-wght-normal.woff2','playfair700.ttf',wght=700)
conv(B+'@fontsource/oranienbaum/files/oranienbaum-latin-400-normal.woff2','oranienbaum.ttf')
for w in (400,500,600,700,800,900): conv(B+'@fontsource-variable/jost/files/jost-latin-wght-normal.woff2',f'jost{w}.ttf',wght=w)
conv(B+'@fontsource-variable/caveat/files/caveat-latin-wght-normal.woff2','caveat600.ttf',wght=600)

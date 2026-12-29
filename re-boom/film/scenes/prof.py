import sys,os,time;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import fx
mode=os.environ.get('MODE','full')
if mode in('noao','none'):
    def ao(s,dist,inside=False,samples=6):
        v=s.n('ShaderNodeValue');v.outputs[0].default_value=.97 if not inside else 1.;return fx.E(s.t,v.outputs[0])
    fx.M.ao=ao
if mode in('none',):
    o=fx.M.n
    def n(s,k,**kw):
        if k=='ShaderNodeBevel': k='ShaderNodeNewGeometry';kw={};r=o(s,k);
        else: return o(s,k,**kw)
        class P:
            inputs={'Radius':type('x',(),{'default_value':0})()};outputs=[r.outputs['Normal']]
        return P
    fx.M.n=n
sys.argv=[a for a in sys.argv];exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'hero.py')).read())

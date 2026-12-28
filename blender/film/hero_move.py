"""movement assembly shared by all shots: loads the calibre, mounts it in the coin, sets its hands"""
from fb import *
RATIO=dict(w_fourth=10/70,w_third=-10/70*10/72,w_center=10/70*10/72*10/84)
def movement(MM,parent,src):
    rear=empty('rear',(0,0,0),parent); rear.rotation_euler=(0,math.pi,0); z=np.load(src); G={}
    for k in dict.fromkeys(q.split('|')[0] for q in z.files):
        part,fin=k.split('.'); 
        if part not in G: G[part]=empty('mv_'+part,tuple(float(q) for q in z[k+'|p']),rear)
        o=mesh('mv_'+k,z[k+'|v'],z[k+'|f'],z[k+'|n'],MM[fin],G[part])
        if fin=='glass': o.visible_shadow=False
    return G
def setz(o,a): o.matrix_basis=Matrix.Translation(o.matrix_basis.translation)@Matrix.Rotation(a,4,'Z')
def pose(G,beat=0.,amp=2.35,day=0.,rotor=0.,wind=0.,train=True):
    """beat: position in half swings of the balance (float)"""
    ph=beat*math.pi; setz(G['balance'],math.sin(ph)*amp); k=math.floor(beat+.5); q=beat+.5-k; st=k+(1-(1-q/.10)**3 if q<.10 else 1)-1; tooth=2*math.pi/20; esc=-st*tooth/2; setz(G['w_escape'],esc)
    side=1 if k%2==0 else -1; e=min(1,q/.09); setz(G['pallet'],side*(2*(1-(1-e)**3)-1)*math.radians(5.2))
    for n,r in RATIO.items(): setz(G[n],-esc*r if train else 0.)
    setz(G['ratchet'],-wind); setz(G['crown'],wind*96/52+math.pi/52); setz(G['days'],day*2*math.pi/7); setz(G['rotor'],rotor); return math.sin(ph)*amp

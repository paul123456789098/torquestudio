# the letters of the well once more: the floor of the ramp used to run through them. patches shots.py, job.py and the list
import sys,json,os
R=sys.argv[1]
def r(p,a,b):
    t=open(p).read()
    if b in t: return print('already',p)
    assert t.count(a)==1,(p,t.count(a),a[:80]); open(p,'w').write(t.replace(a,b)); print('ok',p)
r(R+'shots.py',"if shot=='well': [q.data.materials.__setitem__(0,m['ribd']) for k,q in load('well.npz',m).items() if k.startswith('ribbon_in')]; sun(","if shot=='well': letters(load('well.npz',m),m); sun(")
r(R+'shots.py',"def grown():\n","""def letters(o,m):
    \"\"\"dark inlay at the bottom of the letters; the floor of the ramp stops at the back of the parapet they are cut into\"\"\"
    m['ribd']=concrete('ribd2','rib',26,1.8,off=(3.,0.),tint=(.25,.23,.21))
    for k,q in o.items():
        if k.startswith('ribbon_in'): q.data.materials[0]=m['ribd']
        if k=='ramp': V=np.empty(len(q.data.vertices)*3,np.float32); q.data.vertices.foreach_get('co',V); V=V.reshape(-1,3); d=np.hypot(V[:,0],V[:,1]); V[:,:2]*=np.where(d<7.6,7.711/d,1.)[:,None]; q.data.vertices.foreach_set('co',V.ravel()); q.data.update()
def grown():
""")
r(R+'job.py',"        if cfg.get('gbuf'):","        b=cfg.get('border',{}).get(k); sc.render.use_border=bool(b)\n        if b: sc.render.use_crop_to_border=False; sc.render.border_min_x,sc.render.border_max_x,sc.render.border_min_y,sc.render.border_max_y=b\n        if cfg.get('gbuf'):")

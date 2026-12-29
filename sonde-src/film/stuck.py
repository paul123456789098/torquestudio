# STUCK: the same place as the last stop of the aisle, but only one server is out: the one that keeps the payment waiting
import sys,os; sys.path.insert(0,'/home/claude/work/film')
g_=globals(); RUN0=g_.get('RUN',1); g_['RUN']=0
from fx import *
exec(compile(open(HERE+'/trace.py').read(),'trace','exec'),g_)
P,L,B=build2(g_.get('LITE',0),0.); night(L=L,**g_.get('NIGHT',{})); ZE=(60000,34000,25500,18500,12500,7200,-9000); al=hall.alarm(P,ZE,g_.get('AL',42.)); [group(f'z{k}',[l for i,l in al if i==k]) for k in range(6)]; racks.WAVE['k'].outputs[0].default_value=g_.get('GLOW',7.); racks.WAVE['a'].outputs[0].default_value=-1e6
surf('bladel',(.84,.066,.010),.36,smudge=.07,dust=.10,scr=.30,finger=.20,tile=360,orange=.35,edge=.30,ecol=(.50,.49,.47),coat=.12,var=.07); surf('printw',(.90,.885,.84),.55,smudge=.04)
l=B['ledger-db'][0]; l.location.y-=3912*MS*g_.get('SLIDE',1.)*U
me=l.data.copy(); l.data=me
for i,m in enumerate(me.materials):
    if m and m.name.startswith('bladeh'): me.materials[i]=MATS['bladel']
# the front plate stays dark, so the orange digits stay readable
me.materials.append(MATS['bladeh']); nd=len(me.materials)-1; k0=[i for i,m in enumerate(me.materials) if m and m.name=='bladel']
for p in me.polygons:
    if p.material_index in k0 and p.center.y/U<4.2: p.material_index=nd
# larger print on the side: the name and the seconds
for o in B['ledger-db'][1:]:
    if o.name.startswith(('n.','n')) and o.data: o.hide_render=True
M0=Matrix(((0,0,-1,0),(-1,0,0,0),(0,1,0,0),(0,0,0,1))); x=-220.9; INK=g_.get('INK','ink'); surf('ink',(.86,.84,.79),.5,smudge=.04)
for o in B['ledger-db'][1:]:
    if o.name.startswith('rule_'):
        o.data=o.data.copy(); o.data.materials.clear(); o.data.materials.append(MATS[INK])
def put(txt,size,y,z,al='LEFT'):
    q=D.objects.new('nn',flat(txt,size,INK,'SG600.ttf',al)); link(q); q.parent=l; q.matrix_local=Matrix.Translation(Vector((x-.06,y,z))*U)@M0; q.pass_index=9
put('ledger-db',50,250,17.5)
for t in(1,2,3): put(f'{t} s',22,t*1000*MS-4,61.5)
ky=[area((-1560,5380,1900),(-2060,6640,1010),(260,260),g_.get('KEY',60.),(1.,.96,.92),math.radians(g_.get('SPR',34)))]; group('key',ky)
out='/home/claude/work/film/out/'; A=dict(PATH[4],mm=30,f=2.8); A.update(g_.get('CAM',{})); o=camera(**A); o.data.dof.focus_distance=(Vector((-1900,Y_T-300,1150))*U-o.location).dot(Vector((0,1,0)))
if g_.get('CROP'): expose_crop(out+TAG,W_,H_,S_,g_['CROP'],**{k:v for k,v in g_.get('SH',{}).items() if k!='dw'})
elif g_.get('PLATE'): expose(out+TAG,W_,H_,S_,**g_.get('SH',{}))
else: shoot(out+TAG+'.exr',W_,H_,S_,**g_.get('SH',{}))

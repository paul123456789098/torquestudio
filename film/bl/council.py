# the advisory council as eighteen books: the lens travels down their backs, the one it passes slides out
import os,sys
_h=globals().get('FILM_BL') or (os.path.expanduser('~/claude-blend/assets/re_vera/film/bl') if sys.platform=='darwin' else '/home/claude/film/bl')
exec(compile(open(_h+'/desk.py').read(),'desk','exec'))
CC=['#1c3a72','#e6dfcf','#2a659c','#1f232b','#74212c','#cdd9e1','#1f4438','#8fb9d6','#36424f','#dac79f','#152c52','#8a3b2a','#e1e5e6','#27557f','#46543a','#1b222e','#bccedb','#561d2b']
GOLD_=(.93,.72,.38); PALE_=(.90,.92,.94); DEEP_=srgb('#10203a')
FO=['g','k','s','g','g','k','g','k','s','k','g','g','k','s','g','s','k','g']
def bind(name,col,stamp,foil,pitch=.032,soft=.30,wear=.05):
    """fine bookcloth, letters that cover: gold and white on the dark ones, deep blue on the light ones"""
    return cloth(name,col,pitch,stamp=stamp,wear=wear,sheen=.06,dust=.0,soft=soft,ink={'g':GOLD_,'s':PALE_,'k':DEEP_}[foil],metal=foil=='g')
def pagesm():
    s=N('pg'); P=s.n('TexCoord').outputs['Object']; q=s.sep(P); a=s.noise(s.vec(s.math('MULTIPLY',q[0],.5),s.math('MULTIPLY',q[1],.5),s.math('MULTIPLY',q[2],46.)),1.,4,.7); b=s.noise(P,1.2,4,.6); c=s.ramp(a,[(.28,(.36,.31,.23)),(.55,(.70,.64,.53)),(.8,(.82,.77,.66))]); c=s.mix(1.,c,s.ramp(b,[(.3,.8),(.7,1.05)]),'MULTIPLY'); return s.end(s.set(s.n('BsdfDiffuse'),Color=c,Roughness=.7,Normal=s.bump(a,.8,.02)).outputs[0])
def box(name,x0,x1,y0,y1,z0,z1,mat,bev=.05,uv=None):
    V=[(x,y,z) for z in (z0,z1) for x,y in ((x0,y0),(x1,y0),(x1,y1),(x0,y1))]; F=[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]; o=rawmesh(name,V,F,[(v[0],v[1]) for v in V],None,(mat,),smooth=False)
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=3
    return o
class Council:
    def __init__(s):
        s.B=json.load(open(GEO+'/council3.json')); pg=pagesm(); z=0.; s.R=list(range(len(s.B)))[::-1]   # the first name lies on top
        for k in s.R:
            b=s.B[k]; b['z']=z; T,W,D=b['T'],b['W'],b['D']; cm=bind('cc%d'%k,srgb(CC[k%len(CC)]),TEX+'/council3/c%02d.png'%k if not MAC else TEX+'/council3_c%02d.png'%k,FO[k%len(FO)]); O=[box('bt',-W/2,W/2,-D/2+.55,D/2,0,.26,cm),box('tp',-W/2,W/2,-D/2+.55,D/2,T-.26,T,cm),box('pg',-W/2+.32,W/2-.32,-D/2+.35,D/2-.32,.24,T-.24,pg,.03)]
            O.append(spine(dict(t=T,W=W),cm,front=-D/2,bulge=b['bulge'],n=40)); e=group(O,(b['dx'],b['dy'],z),(0,0,math.radians(b['rot'])),name='book%d'%k); b['e']=e; b['c']=z+T/2; z+=T+.012
        s.H=z
    def set(s):
        wl=N('plaster'); P=wl.n('TexCoord').outputs['Object']; a=wl.noise(P,.05,6,.62); f=wl.noise(P,1.6,6,.65); c=wl.mix(1.,srgb('#a9cbe4'),wl.ramp(a,[(.3,.96),(.7,1.02)]),'MULTIPLY'); w=wl.end(wl.set(wl.n('BsdfDiffuse'),Color=c,Roughness=.8,Normal=wl.bump(f,.05,.05)).outputs[0]); rawmesh('wall',[(-260,46,-60),(260,46,-60),(260,46,240),(-260,46,240)],[(0,1,2,3)],None,None,(w,)); tb=plain('table',srgb('#e4eaee'),.46,0,.35); rawmesh('table',[(-260,-90,0),(260,-90,0),(260,46,0),(-260,46,0)],[(0,1,2,3)],None,None,(tb,))
        T=Vector((0,-6,s.H*.55)); d=Vector((-.62,-.60,.50)).normalized(); L=bpy.data.lights.new('sun','AREA'); L.shape='DISK'; L.size=4.2; L.energy=3100000; L.color=(1.,.90,.76); o=link(bpy.data.objects.new('sun',L)); o.location=T+d*330; o.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler(); o.visible_camera=False
        # the window the sun comes through: bars between panes
        C=T+d*170; r=Vector((0,0,1)).cross(d).normalized(); u=d.cross(r).normalized(); bk=plain('bar',(.02,.02,.02),.9)
        def bar(x,y,w,h): p=[C+r*(x+a*w/2)+u*(y+b*h/2) for a,b in ((-1,-1),(1,-1),(1,1),(-1,1))]; q=rawmesh('bar',[tuple(v) for v in p],[(0,1,2,3)],None,None,(bk,)); q.visible_camera=q.visible_glossy=q.visible_diffuse=False
        for i in range(-4,5): bar(i*19+3,0,3.0,300)
        for j in range(-4,5): bar(0,j*27+4,300,3.0)
        k=area((30,-150,110),(0,0,s.H*.5),(160,120),120000,(.66,.83,1.),'sky'); a=area((-140,-60,60),(0,0,s.H*.5),(60,140),26000,(.85,.93,1.)); k.visible_glossy=True
        cu=cup(3.4,-.6,s.H+.02,rot=math.radians(28)); return s
    def pose(s,u,c):
        """u 0..1: from the cup on the top book to the lowest"""
        top=s.H+23.; zc=top+(s.B[-1]['c']+4.4-top)*u; s.zc=zc
        for b in s.B: q=(zc-b['c'])/2.9; b['p']=2.5*math.exp(-abs(q)**2.6*.9); b['e'].location=(b['dx'],b['dy']-b['p'],b['z'])
        setcam(c,(0,-112.7,zc+4.2),(0,-7.7,zc),100,8.,(0,-8.6,zc),(-.2176,0)); return dict(zc=round(zc,4))

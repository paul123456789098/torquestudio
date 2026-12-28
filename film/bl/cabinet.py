# the archive: four bays of one case, the lens goes down past a hundred questions in five stacks, four safety scores, two letters and the ACEP volume
import os,sys
_h=globals().get('FILM_BL') or (os.path.expanduser('~/claude-blend/assets/re_vera/film/bl') if sys.platform=='darwin' else '/home/claude/film/bl')
exec(compile(open(_h+'/council.py').read(),'council','exec'))
BAY=22.8; BT_=2.2; FR=-9.; BACK=13.; OPEN=BAY-BT_
def shelf_paint():
    """a shelf that was painted by hand years ago: strokes along the board, dents, the edge rubbed down to the primer and the wood here and there"""
    s=N('lacquer'); P=s.n('TexCoord').outputs['Object']; q=s.sep(P); g=s.noise(s.vec(s.math('MULTIPLY',q[0],.16),s.math('MULTIPLY',q[1],3.4),s.math('MULTIPLY',q[2],3.4)),1.,6,.62); g2=s.noise(s.vec(s.math('MULTIPLY',q[0],.55),s.math('MULTIPLY',q[1],26.),s.math('MULTIPLY',q[2],26.)),1.,3,.5); a=s.noise(P,.35,5,.6); pit=s.ramp(s.noise(P,1.9,4,.62),[(.70,0.),(.76,1.)])
    c=s.mix(1.,srgb('#e6ecef'),s.ramp(a,[(.3,.93),(.7,1.02)]),'MULTIPLY'); c=s.mix(1.,c,s.ramp(g,[(.3,.955),(.7,1.02)]),'MULTIPLY')
    bv=s.n('Bevel'); bv.samples=6; bv.inputs['Radius'].default_value=.17; dt=s.n('VectorMath',operation='DOT_PRODUCT'); s.l(bv.outputs[0],dt.inputs[0]); s.l(s.n('NewGeometry').outputs['True Normal'],dt.inputs[1]); ed=s.math('SUBTRACT',1.,dt.outputs['Value']); wn=s.noise(s.vec(s.math('MULTIPLY',q[0],1.1),s.math('MULTIPLY',q[1],3.),s.math('MULTIPLY',q[2],3.)),1.,6,.72)
    w=s.ramp(s.math('MULTIPLY',ed,s.ramp(wn,[(.42,0.),(.58,1.)])),[(.006,0.),(.020,1.)]); c=s.mix(w,c,s.mix(s.ramp(s.noise(P,5.,3,.6),[(.45,0.),(.60,1.)]),(.62,.60,.55),(.33,.25,.17))); c=s.mix(s.math('MULTIPLY',pit,.30),c,(.55,.55,.54))
    p=s.set(s.n('BsdfPrincipled'),Base_Color=c,Roughness=s.math('MULTIPLY_ADD',a,.2,.36),Normal=s.bump(s.math('ADD',s.math('ADD',g,s.math('MULTIPLY',g2,.10)),s.math('MULTIPLY',s.math('ADD',pit,w),-1.1)),.26,.06)); return s.end(p.outputs[0])
def daylight(z,power=1.,golden=0.):
    """sun through a window with bars, low from the left"""
    T=Vector((0,-6,z)); d=Vector((-.62,-.60,.42)).normalized(); L=bpy.data.lights.new('sun','AREA'); L.shape='DISK'; L.size=4.2; L.energy=3100000*power; L.color=(1.,.90,.76); o=link(bpy.data.objects.new('sun',L)); o.location=T+d*330; o.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler(); o.visible_camera=False; C=T+d*170; r=Vector((0,0,1)).cross(d).normalized(); u=d.cross(r).normalized(); bk=plain('bar',(.02,.02,.02),.9)
    def bar(x,y,w,h): p=[C+r*(x+a*w/2)+u*(y+b*h/2) for a,b in ((-1,-1),(1,-1),(1,1),(-1,1))]; q=rawmesh('bar',[tuple(v) for v in p],[(0,1,2,3)],None,None,(bk,)); q.visible_camera=q.visible_glossy=q.visible_diffuse=False
    for i in range(-5,6): bar(i*21+5,0,3.0,300)
    for j in range(-6,7): bar(0,j*26+7,300,3.0)
class Cabinet:
    STK=[-14.,-7.,0.,7.,14.]; SW,SD,CT=5.0,6.4,.085
    def __init__(s):
        lp=shelf_paint(); wl=N('back'); P=wl.n('TexCoord').outputs['Object']; a=wl.noise(P,.06,6,.62); f=wl.noise(P,1.6,6,.65); c=wl.mix(1.,srgb('#a4c8e2'),wl.ramp(a,[(.3,.88),(.7,1.05)]),'MULTIPLY'); wm=wl.end(wl.set(wl.n('BsdfDiffuse'),Color=c,Roughness=.8,Normal=wl.bump(f,.2,.1)).outputs[0]); rawmesh('wall',[(-60,BACK,-130),(60,BACK,-130),(60,BACK,40),(-60,BACK,40)],[(0,1,2,3)],None,None,(wm,))
        for i in range(-1,5): z=-BAY*i-OPEN; box('shelf',-60,60,-11.,BACK,z-BT_,z,lp,.10)
        rng=np.random.default_rng(3)
        # bay 1: five stacks of a hundred cards
        cm=N('card'); a_=cm.attr('info'); c0=cm.sep(a_.outputs['Color']); P=cm.n('TexCoord').outputs['Object']; fb=cm.noise(P,16.,5,.7); col=cm.mix(1.,(.83,.80,.725),cm.ramp(c0[0],[(0.,.86),(.5,.97),(1.,1.03)]),'MULTIPLY'); col=cm.mix(1.,col,cm.ramp(fb,[(.25,.95),(.75,1.03)]),'MULTIPLY'); cmat=cm.end(cm.set(cm.n('BsdfDiffuse'),Color=col,Roughness=.6,Normal=cm.bump(fb,.3,.01)).outputs[0]); V=[];F=[];A=[];n=0; zb=-OPEN; t=s.CT; W,D=s.SW,s.SD
        for k,x in enumerate(s.STK):
            dx=dy=0.
            for i in range(100):
                dx=dx*.9+rng.normal()*.016; dy=dy*.9+rng.normal()*.016; r=rng.normal()*.0035; c_,s_=math.cos(r),math.sin(r); h=rng.random(); rr=.16; cr=[(sx*(W/2-rr)+rr*math.cos(an),sy*(D/2-rr)+rr*math.sin(an)) for sx,sy,a0 in ((1,-1,-90),(1,1,0),(-1,1,90),(-1,-1,180)) for an in np.radians(np.linspace(a0,a0+90,5))]; m=len(cr)
                for zz in (zb+i*t+.004,zb+(i+1)*t-.004): V+=[(x+dx+p*c_-q*s_,FR+D/2+dy+p*s_+q*c_,zz) for p,q in cr]
                A+=[(h,k,i/100.,0)]*(2*m); F+=[tuple(range(n,n+m))[::-1],tuple(range(n+m,n+2*m))]+[(n+j,n+(j+1)%m,n+m+(j+1)%m,n+m+j) for j in range(m)]; n+=2*m
        me=bpy.data.meshes.new('cards'); me.from_pydata(V,[],F); at=me.attributes.new('info','FLOAT_COLOR','POINT'); at.data.foreach_set('color',np.array(A,np.float32).ravel()); me.materials.append(cmat); link(bpy.data.objects.new('cards',me))
        # bay 2: a book is as long as its score
        pg=pagesm(); T=2.92; z=-BAY-OPEN; cc=['#e2dccd','#3a4654','#7b2530','#2f9fd6']; fo=['k','s','g','n']; L=json.load(open(GEO+'/noharm.json')); X0_=-6.9
        for k,b in enumerate(L):
            w=b['W']; c=cloth_ink('nh%d'%k,srgb(cc[k]),TEX+'/nh_%d.png'%k,fo[k],.05); O=[box('bt',-w/2,w/2,-7+.55,7,0,.26,c),box('tp',-w/2,w/2,-7+.55,7,T-.26,T,c),box('pg',-w/2+.32,w/2-.32,-7+.35,6.7,.24,T-.24,pg,.03),spine(dict(t=T,W=w),c,front=-7.,bulge=[.5,.2,.6,.45][k],n=40)]; group(O,(X0_+w/2,FR+7.7+[.1,-.2,.15,0][k],z),(0,0,math.radians([.5,-.3,.2,0][k])),name='nh%d'%k); z+=T+.012
        # bay 3: two letters stand against a pair of old volumes
        st=stock('letter',(.83,.81,.755),1.2); z=-BAY*2-OPEN
        def leaf(x,w,h,lean,seed,y): 
            nx,ny=60,60; U,Vv=np.meshgrid(np.linspace(-w/2,w/2,nx+1),np.linspace(0,h,ny+1)); bw=.10*np.sin(U/w*3.1+seed)*(Vv/h)+.16*((U/(w/2))**2)*(-1)**seed*(Vv/h)**1.5; Y=y+Vv*math.sin(lean)+bw; Zz=z+Vv*math.cos(lean)+.004; P=np.stack([x+U,Y,Zz],-1).reshape(-1,3); I=np.arange((nx+1)*(ny+1)).reshape(ny+1,nx+1); F=np.stack([I[:-1,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1]],-1).reshape(-1,4); o=rawmesh('letter',P,F,np.stack([U+seed*9,Vv],-1).reshape(-1,2),None,(st,)); m=o.modifiers.new('t','SOLIDIFY'); m.thickness=.07; m.offset=1
        leaf(-9.6,14.6,12.6,math.radians(5),1,FR+.2); leaf(8.6,17.4,15.6,math.radians(5),2,FR+.2)
        for x,w,h,c,q in ((-12.,5.2,14.4,'#24493d',0),(-6.6,3.4,13.2,'#7b2530',1),(4.6,4.2,16.6,'#1f3f78',2),(9.2,3.8,17.4,'#8fb7d3',3),(13.4,4.,16.,'#23262d',4)): c_=cloth('st%d'%q,srgb(c),.05,sheen=.1,wear=.4); O=[box('b',-w/2,w/2,0,13,0,h,c_,.10)]; group(O,(x,FR+2.1+q%2*.3,z),(0,0,math.radians((-1)**q*1.2)))
        # bay 4: the ACEP volume, face out
        z=-BAY*3-OPEN; w,h=13.4,18.6; c=cloth_ink('acep',srgb('#17325c'),TEX+'/acep_cover.png','g',.05,wear=.12,dust=.03); o=box('cover',-w/2,w/2,-.16,.16,0,h,c,.07); at=o.data.attributes.new('st','FLOAT2','POINT'); at.data.foreach_set('vector',np.array([((v.co.x+w/2)/w,v.co.z/h) for v in o.data.vertices],np.float32).ravel()); at=o.data.attributes['uv0']; at.data.foreach_set('vector',np.array([(v.co.x,v.co.z) for v in o.data.vertices],np.float32).ravel()); O=[o,box('bk',-w/2,w/2,2.9,3.2,0,h,cloth('acb',srgb('#17325c'),.05,sheen=.1),.07),box('pgs',-w/2+.3,w/2-.35,.14,2.92,.3,h-.3,pg,.03)]; group(O,(8.7,FR+1.0,z+.02),(math.radians(-6.5),0,math.radians(-4)),name='acep')
        s.keep=O
    def pose(s,u,c):
        zc=10.4+(-BAY*3-OPEN/2+.2-10.4)*u; setcam(c,(0,FR-105,zc),(0,FR,zc),100,4.,(0,FR-.1,zc),(0,0)); return dict(zc=round(zc,4))

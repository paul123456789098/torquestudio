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
    w=s.ramp(s.math('MULTIPLY',ed,s.ramp(wn,[(.56,0.),(.70,1.)])),[(.006,0.),(.020,1.)]); c=s.mix(w,c,s.mix(s.ramp(s.noise(P,5.,3,.6),[(.45,0.),(.60,1.)]),(.62,.60,.55),(.33,.25,.17))); c=s.mix(s.math('MULTIPLY',pit,.10),c,(.55,.55,.54))
    p=s.set(s.n('BsdfPrincipled'),Base_Color=c,Roughness=s.math('MULTIPLY_ADD',a,.2,.36),Normal=s.bump(s.math('ADD',s.math('ADD',g,s.math('MULTIPLY',g2,.10)),s.math('MULTIPLY',s.math('ADD',s.math('MULTIPLY',pit,.4),w),-1.1)),.26,.06)); return s.end(p.outputs[0])
def daylight(z,power=1.,golden=0.):
    """sun through a window with bars, low from the left"""
    T=Vector((0,-6,z)); d=Vector((-.62,-.60,.42)).normalized(); L=bpy.data.lights.new('sun','AREA'); L.shape='DISK'; L.size=4.2; L.energy=3100000*power; L.color=(1.,.90,.76); o=link(bpy.data.objects.new('sun',L)); o.location=T+d*330; o.rotation_euler=(-d).to_track_quat('-Z','Y').to_euler(); o.visible_camera=False; C=T+d*170; r=Vector((0,0,1)).cross(d).normalized(); u=d.cross(r).normalized(); bk=plain('bar',(.02,.02,.02),.9)
    def bar(x,y,w,h): p=[C+r*(x+a*w/2)+u*(y+b*h/2) for a,b in ((-1,-1),(1,-1),(1,1),(-1,1))]; q=rawmesh('bar',[tuple(v) for v in p],[(0,1,2,3)],None,None,(bk,)); q.visible_camera=q.visible_glossy=q.visible_diffuse=False
    for i in range(-5,6): bar(i*21+1.9,0,3.0,300)
    for j in range(-6,7): bar(0,j*26+7,300,3.0)
def clear_letters(breath=.78,wide=4.2,side=4.):
    """the bars of the window throw no shadow on what has to be read: the letters get the same sun through an open window"""
    sn=bpy.data.objects['sun']; LT=[o for o in bpy.data.objects if o.name.startswith('letter')]; BR=[o for o in bpy.data.objects if o.name.startswith('bar')]; co=lambda n,O:(lambda c:[c.objects.link(o) for o in O] and c)(bpy.data.collections.new(n))
    a=co('notletters',LT); sn.light_linking.receiver_collection=a
    for q in a.collection_objects: q.light_linking.link_state='EXCLUDE'
    s2=sn.copy(); s2.data=sn.data.copy(); s2.name='sun_letters'; link(s2); s2.light_linking.receiver_collection=co('letters',LT); b=co('nobars',BR); s2.light_linking.blocker_collection=b
    for q in b.collection_objects: q.light_linking.link_state='EXCLUDE'
    # one bar still falls between the two sheets, over their empty margins: without it they look cut out
    s3=sn.copy(); s3.data=sn.data.copy(); s3.name='sun_breath'; link(s3); s3.light_linking.receiver_collection=co('letters2',LT); s3.data.size=wide; s3.location.x+=side; e=sn.data.energy; s2.data.energy=e*(1-breath); s3.data.energy=e*breath
class Cabinet:
    STK=[-13.7,-6.85,0.,6.85,13.7]; SW,SD,CT=5.7,6.4,.085
    def __init__(s):
        lp=shelf_paint(); wl=N('back'); P=wl.n('TexCoord').outputs['Object']; a=wl.noise(P,.06,6,.62); f=wl.noise(P,1.6,6,.65); c=wl.mix(1.,srgb('#2a6592'),wl.ramp(a,[(.3,.95),(.7,1.03)]),'MULTIPLY'); wm=wl.end(wl.set(wl.n('BsdfDiffuse'),Color=c,Roughness=.8,Normal=wl.bump(f,.05,.05)).outputs[0]); rawmesh('wall',[(-60,BACK,-130),(60,BACK,-130),(60,BACK,40),(-60,BACK,40)],[(0,1,2,3)],None,None,(wm,))
        for i in range(-1,5): z=-BAY*i-OPEN; box('shelf',-60,60,-11.,BACK,z-BT_,z,lp,.10)
        rng=np.random.default_rng(3)
        # bay 1: five stacks of a hundred cards
        cm=N('card'); a_=cm.attr('info'); c0=cm.sep(a_.outputs['Color']); P=cm.n('TexCoord').outputs['Object']; fb=cm.noise(P,16.,5,.7); col=cm.mix(1.,(.83,.80,.725),cm.ramp(c0[0],[(0.,.90),(.5,.98),(1.,1.02)]),'MULTIPLY'); col=cm.mix(1.,col,cm.ramp(fb,[(.25,.985),(.75,1.01)]),'MULTIPLY'); cmat=cm.end(cm.set(cm.n('BsdfDiffuse'),Color=col,Roughness=.6,Normal=cm.bump(fb,.3,.01)).outputs[0]); V=[];F=[];A=[];n=0; zb=-OPEN; t=s.CT; W,D=s.SW,s.SD
        for k,x in enumerate(s.STK):
            dx=dy=0.
            for i in range(100):
                dx=dx*.9+rng.normal()*.016; dy=dy*.9+rng.normal()*.016; r=rng.normal()*.0035; c_,s_=math.cos(r),math.sin(r); h=rng.random(); rr=.16; cr=[(sx*(W/2-rr)+rr*math.cos(an),sy*(D/2-rr)+rr*math.sin(an)) for sx,sy,a0 in ((1,-1,-90),(1,1,0),(-1,1,90),(-1,-1,180)) for an in np.radians(np.linspace(a0,a0+90,5))]; m=len(cr)
                for zz in (zb+i*t+.004,zb+(i+1)*t-.004): V+=[(x+dx+p*c_-q*s_,FR+D/2+dy+p*s_+q*c_,zz) for p,q in cr]
                A+=[(h,k,i/100.,0)]*(2*m); F+=[tuple(range(n,n+m))[::-1],tuple(range(n+m,n+2*m))]+[(n+j,n+(j+1)%m,n+m+(j+1)%m,n+m+j) for j in range(m)]; n+=2*m
        me=bpy.data.meshes.new('cards'); me.from_pydata(V,[],F); at=me.attributes.new('info','FLOAT_COLOR','POINT'); at.data.foreach_set('color',np.array(A,np.float32).ravel()); me.materials.append(cmat); link(bpy.data.objects.new('cards',me))
        # bay 2: a book is as long as its score
        pg=pagesm(); T=2.92; z=-BAY-OPEN; cc=['#e2dccd','#36424f','#74212c','#35a6de']; fo=['k','s','g','k']; L=json.load(open(GEO+'/noharm3.json')); X0_=-16.55
        for k,b in enumerate(L):
            w=b['W']; c=bind('nh%d'%k,srgb(cc[k]),TEX+'/nh3_%d.png'%k,fo[k]); O=[box('bt',-w/2,w/2,-7+.55,7,0,.26,c),box('tp',-w/2,w/2,-7+.55,7,T-.26,T,c),box('pg',-w/2+.32,w/2-.32,-7+.35,6.7,.24,T-.24,pg,.03),spine(dict(t=T,W=w),c,front=-7.,bulge=[.5,.2,.6,.45][k],n=40)]; group(O,(X0_+w/2,FR+7.7+[.1,-.2,.15,0][k],z),(0,0,math.radians([.5,-.3,.2,0][k])),name='nh%d'%k); z+=T+.012
        # bay 3: two letters stand against a pair of old volumes
        st=fine('letter',(.86,.85,.82)); z=-BAY*2-OPEN
        def leaf(x,w,h,lean,seed,y):
            """a sheet that leans: it bows a little between the shelf and the books, its upper corners come towards the room"""
            nx,ny=80,80; U,Vv=np.meshgrid(np.linspace(-w/2,w/2,nx+1),np.linspace(0,h,ny+1)); u,v=U/(w/2),Vv/h; sg=(-1)**seed
            bw=.20*np.sin(v*math.pi)-.95*np.abs(u-.12*sg)**2.4*(.20+.80*v**1.3)-.16*np.sin(u*2.2+seed)*v+.030*(_fbm(U.ravel()*.16+seed*5,Vv.ravel()*.16,seed+3,3).reshape(U.shape)-.5)*2
            Y=y+Vv*math.sin(lean)+bw; Zz=z+Vv*math.cos(lean)+.004; P=np.stack([x+U,Y,Zz],-1).reshape(-1,3); I=np.arange((nx+1)*(ny+1)).reshape(ny+1,nx+1); F=np.stack([I[:-1,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1]],-1).reshape(-1,4); o=rawmesh('letter',P,F,np.stack([U+seed*9,Vv],-1).reshape(-1,2),None,(st,)); m=o.modifiers.new('t','SOLIDIFY'); m.thickness=.032; m.offset=1
        leaf(-8.85,15.4,15.2,math.radians(4),1,FR+.45); leaf(8.1,16.9,17.2,math.radians(4),2,FR+.45)
        # they lean on volumes of the council that stand upright here
        CB=json.load(open(GEO+'/council3.json'))
        for x,k,dy in ((-14.6,6,.10),(-11.7,8,.35),(-6.1,4,.0),(3.0,0,.15),(9.4,7,.05),(12.6,3,.30),(15.3,10,.1)):
            b=CB[k]; T,W=b['T'],b['W']; c_=bind('up%d'%k,srgb(CC[k]),TEX+'/council3/c%02d.png'%k if not MAC else TEX+'/council3_c%02d.png'%k,FO[k]); O=[box('bt',-W/2,W/2,-6.5+.55,6.5,0,.26,c_),box('tp',-W/2,W/2,-6.5+.55,6.5,T-.26,T,c_),box('pg',-W/2+.32,W/2-.32,-6.5+.35,6.2,.24,T-.24,pg,.03),spine(dict(t=T,W=W),c_,front=-6.5,bulge=b['bulge'],n=40)]; group(O,(x+T/2,FR+2.15+6.5+dy,z+W/2+.004),(0,math.radians(-90),0),name='up%d'%k)
        # bay 4: the ACEP volume, face out
        z=-BAY*3-OPEN; w,h=13.4,18.6; c=bind('acep',srgb('#142c54'),TEX+'/acep3.png','g',wear=0.); o=box('cover',-w/2,w/2,-.16,.16,0,h,c,.07); at=o.data.attributes.new('st','FLOAT2','POINT'); at.data.foreach_set('vector',np.array([((v.co.x+w/2)/w,v.co.z/h) for v in o.data.vertices],np.float32).ravel()); at=o.data.attributes['uv0']; at.data.foreach_set('vector',np.array([(v.co.x,v.co.z) for v in o.data.vertices],np.float32).ravel()); O=[o,box('bk',-w/2,w/2,2.9,3.2,0,h,cloth('acb',srgb('#142c54'),.032,sheen=.06,dust=0.,wear=0.,soft=.3),.07),box('pgs',-w/2+.3,w/2-.35,.14,2.92,.3,h-.3,pg,.03)]; group(O,(8.4,FR+1.0,z+.02),(math.radians(-6.5),0,math.radians(-4)),name='acep')
        s.keep=O
    def pose(s,u,c):
        zc=10.4+(-BAY*3-OPEN/2+.2-10.4)*u; setcam(c,(0,FR-105,zc),(0,FR,zc),100,7.,(0,FR-.1,zc),(0,0)); return dict(zc=round(zc,4))

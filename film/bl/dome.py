# a bell jar comes down over the heart; the standards are etched into the glass
import os,sys
_h=globals().get('FILM_BL') or (os.path.expanduser('~/claude-blend/assets/re_vera/film/bl') if sys.platform=='darwin' else '/home/claude/film/bl')
exec(compile(open(_h+'/desk.py').read(),'desk','exec'))
JR,JH,JW=14.5,15.2,.34
def jar():
    g=N('glass'); P=g.n('TexCoord').outputs['Object']; sm=g.noise(P,.55,6,.7); fp=g.ramp(sm,[(.56,0.),(.80,.10)]); gl=g.set(g.n('BsdfGlass'),Color=(.985,.995,1.,1),Roughness=g.math('ADD',fp,.004),IOR=1.47,Normal=g.bump(g.noise(P,.16,3,.5),.05,.25)); tr=g.set(g.n('BsdfTransparent'),Color=(.93,.95,.96,1)); lp=g.n('LightPath'); sh=g.math('MAXIMUM',lp.outputs['Is Shadow Ray'],lp.outputs['Is Diffuse Ray']); m=g.n('MixShader'); g.l(sh,m.inputs[0]); g.l(gl.outputs[0],m.inputs[1]); g.l(tr.outputs[0],m.inputs[2])
    et=g.img(TEX+'/etch.png',g.attr('uv0').outputs['Vector'],True,'CLIP').outputs[0]; fr=g.set(g.n('BsdfDiffuse'),Color=(.86,.90,.94,1)); ft=g.set(g.n('BsdfTranslucent'),Color=(.86,.92,.98,1)); mm=g.n('MixShader'); mm.inputs[0].default_value=.55; g.l(fr.outputs[0],mm.inputs[1]); g.l(ft.outputs[0],mm.inputs[2]); e=g.n('MixShader'); g.l(g.math('MULTIPLY',et,0.),e.inputs[0])  # the glass stays clear: the standards are set beside it, where they can be read
    g.l(m.outputs[0],e.inputs[1]); g.l(mm.outputs[0],e.inputs[2]); mat=g.end(e.outputs[0])
    n=360; a=np.linspace(0,2*np.pi,n+1); hz=lambda R,H:[(z,R) for z in np.linspace(0,H,24)]+[(H+R*.86*math.sin(t),R*math.cos(t)) for t in np.linspace(0,math.pi/2,40)[1:-1]]+[(H+R*.86,.35)]
    out=[(.0,JR-.17),(.03,JR-.05),(.12,JR+.05),(.30,JR+.09),(.50,JR+.03)]+hz(JR,JH)[2:]; kn=out[-1][0]; out=out[:-1]+[(kn-.02,1.6),(kn+.10,.75),(kn+.5,.62),(kn+.9,.85),(kn+1.5,1.32),(kn+2.2,1.42),(kn+2.8,1.12),(kn+3.15,.55),(kn+3.22,.0)]
    inn=[(.0,JR-.17),(.05,JR-.30)]+[(z,r-JW) for z,r in hz(JR,JH)[1:-1]]+[(JH+(JR-JW)*.86,.0)]
    def sheet(P,nm,uv):
        V=[];U=[]
        for z,r in P: V.append(np.stack([r*np.cos(a),r*np.sin(a),np.full(n+1,z)],1)); U.append(np.stack([(a+math.pi/2)/(2*np.pi)%1 if False else ((a/(2*np.pi)+.75)%1.0000001),np.full(n+1,(z-17.2)/4.4 if uv else -5.)],1))
        m=len(P); I=np.arange(m*(n+1)).reshape(m,n+1); F=np.stack([I[:-1,:-1],I[:-1,1:],I[1:,1:],I[1:,:-1]],-1).reshape(-1,4); F=F if nm=='jo' else F[:,::-1]; o=rawmesh(nm,np.vstack(V),F,np.vstack(U),None,(mat,)); o.pass_index=1; return o
    # the seam of u lies at the back
    e=group([sheet(out,'jo',True),sheet(inn,'ji',False)],(0,0,0),(0,0,0),name='jar'); return e
class Dome:
    def __init__(s,sheets=True):
        s.st,s.c=theset(); s.j=jar(); s.sky=bpy.data.objects.get('wall')
    def pose(s,u):
        """u 0..1: the jar comes from above the frame and settles; 1..2: the lens walks round it"""
        q=min(u,1.); h=33*(1-q)+.10; s.h=h; s.j.location=(0,0,h); a=math.radians(-21*max(0,u-1.)); x,y=3+(1-q)*3,-166+(1-q)*5; X,Y=x*math.cos(a)-y*math.sin(a),x*math.sin(a)+y*math.cos(a); setcam(s.c,(X,Y,27),(0,0,14.4),85,3.2,(9*math.sin(a),-9*math.cos(a),11),(-.17,-.004)); return dict(h=round(h,4))

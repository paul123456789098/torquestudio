# sky panoramas for every hour of the film: physical air from Blender, clouds marched on top
import sys,ctypes as C,numpy as np,time,os,math; sys.path.insert(0,'.')
from lib import *; import grade,cv2
def air(elev,W,H,dust=2.2,k=.16,az=0,out='/tmp/air'):
    s=reset(); w,sk,bg=sky(elev,0,k,False,1.15,dust,1.6); a=math.radians(az); sk.sun_rotation=math.atan2(math.cos(a),math.sin(a))
    c=bpy.data.cameras.new('c'); o=bpy.data.objects.new('c',c); s.collection.objects.link(o); s.camera=o; c.type='PANO'
    p=c if hasattr(c,'panorama_type') else c.cycles; p.panorama_type='EQUIRECTANGULAR'; p.latitude_min=0; p.latitude_max=math.pi/2; o.rotation_euler=(math.pi/2,0,0)
    setup(W,H,1,out,100,True); s.cycles.use_denoising=False; render(); x=grade.load(out+'.exr'); return x   # middle column looks along +y, azimuth grows to the right
def make(name,elev,az,sunc,layers,W=6144,H=1536,amb=None,hor=None,dust=2.2,k=.16,disc=60,steps=40,seed=4,gain=1.):
    x=air(elev,W//4,H//4,dust,k,az); x=cv2.resize(x,(W,H),interpolation=cv2.INTER_CUBIC); x=np.maximum(x,0)
    # turn columns: here u=0..1 is azimuth -180..180 from +x, counter clockwise
    u=(np.arange(W)+.5)/W*360-180; src=((90-u)%360)/360; mx=((src+.5)%1*W).astype(int)%W; x=x[:,mx].copy(order='C').astype('f')
    a,e=math.radians(az),math.radians(elev); S=np.array([math.cos(a)*math.cos(e),math.sin(a)*math.cos(e),math.sin(e)],'f'); up=x[:H//2].mean((0,1)); am=np.array(amb if amb is not None else up*1.1,'f'); ho=np.array(hor if hor is not None else x[int(H*.9)].mean(0),'f')
    L=C.CDLL('./sky.so'); f=lambda q:q.ctypes.data_as(C.POINTER(C.c_float)); t=time.time(); L.init(seed); lay=np.array(layers,'f'); sc=np.array(sunc,'f'); x=np.ascontiguousarray(x); L.clouds(W,H,f(x),f(S),f(sc),f(am),f(ho),len(layers),f(lay),steps); print(name,'clouds',round(time.time()-t,1),'s','up',up,'hor',ho)
    if disc:
        el=(1-(np.arange(H)+.5)/H)*math.pi/2; A=np.radians(u); d=np.stack([np.cos(A)[None]*np.cos(el)[:,None],np.sin(A)[None]*np.cos(el)[:,None],np.broadcast_to(np.sin(el)[:,None],(H,W))],-1); an=np.degrees(np.arccos(np.clip(d@S,-1,1))); x+=(disc*np.clip((.30-an)/.05,0,1))[...,None]*np.array([1,.72,.42],'f')
    np.save(f'out/sky_{name}.npy',(x*gain).astype('f2')); return x
def knee(x,k=1.0,top=3.6):
    # a sensor with a long shoulder: the glow round the sun keeps its colour
    L=x.max(-1,keepdims=True); f=np.where(L>k,(k+(top-k)*(1-np.exp(-(L-k)/(top-k))))/np.maximum(L,1e-6),1); y=x*f; w=np.clip((L-1.2)/5,0,1); return y*(1-w+w*np.array([1.08,.86,.62],'f'))
if __name__=='__main__':
    # z0 z1 scale cover density detail stretchx stretchy offsetx offsety
    x=make('sunset',11.2,-14,(1.25,.62,.30),[(2600,3300,5200,.47,.0052,.34,1,1.5,.1,.7),(7600,7900,16000,.50,.0011,.25,.55,2.6,.4,.2)])
    y=grade.film(x[:, 6144//2-900:6144//2+900][300:],-.2,grain=.3); grade.save(y,'out/v.jpg')
def exr(name,ground=(.05,.045,.04)):
    # for Blender: full sphere, column 0 at azimuth +180 going clockwise
    import OpenEXR; x=np.load(f'out/sky_{name}.npy').astype('f'); H,W,_=x.shape; y=np.concatenate([x,np.broadcast_to(np.array(ground,'f'),(H,W,3))])[:,::-1]; y=np.ascontiguousarray(y.astype('f2'))
    with OpenEXR.File({'compression':OpenEXR.DWAA_COMPRESSION,'type':OpenEXR.scanlineimage},{'RGB':y}) as f: f.write(f'sky_{name}.exr')
    print(name,os.path.getsize(f'sky_{name}.exr')//1024,'KB')

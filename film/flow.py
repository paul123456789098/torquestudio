# motion and depth of every take, from the same scene the pictures are made of
import ctypes,numpy as np,sys,os,json,time,math; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
import bpy; L=ctypes.CDLL(os.path.join(H,'libflow.so')); P=lambda a:a.ctypes.data_as(ctypes.c_void_p); F=ctypes.c_float
class Flow:
    def __init__(self,shot,W=480,Hh=270,skip=()):
        self.s=shot; self.W,self.H=W,Hh; V=[];T=[];vo=[];to=[];b=0; self.ob=[]; self.dy=[]
        for o in bpy.context.scene.objects:
            if o.type!='MESH' or not o.visible_camera or o.name.startswith(skip) or any(o.name.startswith(k) for k in('soft','tb','edge','bar','her','w-','l0','tun','wb','c0','c1','c2','c3','c4','c5','c6','gate','board','ad','ex','win','glint')) : continue
            me=o.data; v=np.empty(len(me.vertices)*3,'f4'); me.vertices.foreach_get('co',v); me.calc_loop_triangles(); t=np.empty(len(me.loop_triangles)*3,'i4'); me.loop_triangles.foreach_get('vertices',t); k=len(self.ob); self.ob.append(o); n=len(v)//3; V.append(v.reshape(-1,3)); T.append(t.reshape(-1,3)+b); vo.append(np.full(n,k,'i4')); to.append(np.full(len(t)//3,k,'i4')); 
            if o.name.startswith(('curtain','bgrit','blint')): self.dy.append((o,b,n))
            b+=n
        self.L=np.vstack(V); self.T=np.vstack(T).astype('i4').copy(); self.vo=np.concatenate(vo); self.to=np.concatenate(to); print('flow: objects',len(self.ob),'triangles',len(self.T),flush=True); self.c={}
    def state(self,f):
        if f in self.c: return self.c[f]
        self.s.set(f); bpy.context.view_layer.update(); M=np.empty((len(self.ob),12),'f4')
        for i,o in enumerate(self.ob): 
            m=np.array(o.matrix_world,'f4')[:3]; M[i]=m.ravel() if not o.hide_render else 0
            if o.hide_render: M[i,3]=M[i,7]=M[i,11]=1e6
        for o,b,n in self.dy: v=np.empty(n*3,'f4'); o.data.vertices.foreach_get('co',v); self.L[b:b+n]=v.reshape(-1,3)
        O=np.empty_like(self.L); L.xform(P(self.L),P(self.vo),len(self.L),P(M),P(O)); cam=bpy.context.scene.camera; m=np.array(cam.matrix_world,'f4'); C=np.r_[m[:3,0],m[:3,1],m[:3,2],m[:3,3]].astype('f4'); fx=cam.data.lens/36.*self.W; st=dict(V=O,C=C,fx=fx)
        W,Hh=self.W,self.H; Z=np.empty((Hh,W),'f4');I=np.empty((Hh,W),'i4');B=np.empty((Hh,W,2),'f4'); L.raster(P(O),len(O),P(self.T),len(self.T),P(self.to),P(C),F(fx),W,Hh,F(.02),P(Z),P(I),P(B)); st.update(Z=Z,I=I,B=B); self.c[f]=st
        if len(self.c)>3: self.c.pop(next(iter(self.c)))
        return st
    def go(self,a,b):
        """flow from frame a to frame b at the points of a, in pixels of a 1920 frame; and the depth there"""
        A,Bs=self.state(a),self.state(b); O=np.empty((self.H,self.W,3),'f4'); L.move(P(Bs['V']),P(self.T),P(A['I']),P(A['B']),P(Bs['C']),F(Bs['fx']),self.W,self.H,P(O)); return O[...,:2]*(1920./self.W),A['Z'],O[...,2]

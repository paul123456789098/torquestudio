# joins a zone, unwraps it, adds light probes, writes browser geometry and the pack for the Mac
import sys; from zones import *
import zones, pickle
def probes(z,res,rows):
    """tiny cubes on a grid; every side owns a 4x4 block at the bottom of the light map"""
    x0,x1,y0,y1,z0,z1,nx,ny,nz_=z.probe; X=np.linspace(x0,x1,nx); Y=np.linspace(y0,y1,ny); Z=np.linspace(z0,z1,nz_); vs=[];fs=[];uv=[]; h=.002; c=0; per=res//4
    D=[(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]
    for k in range(nz_):
        for j in range(ny):
            for i in range(nx):
                p=np.array([X[i],Y[j],Z[k]])
                for d in D:
                    d=np.array(d,float); T,B=frame(d[None]); T,B=T[0],B[0]; q=[p+h*(d-T-B),p+h*(d+T-B),p+h*(d+T+B),p+h*(d-T+B)]; a=len(vs); vs+=[tuple(v) for v in q]; fs.append((a,a+1,a+2,a+3)); bx,by=(c%per)*4,(c//per)*4; uv+=[(bx,by),(bx+4,by),(bx+4,by+4),(bx,by+4)]; c+=1
    assert (c-1)//per*4+4<=rows,(c,rows)
    me=bpy.data.meshes.new('probes'); me.from_pydata([P(*v) for v in vs],[],fs); me.materials.append(M('block')); u=me.uv_layers.new(name='uv1'); u.data.foreach_set('uv',(np.array(uv,np.float32)/res).ravel()); a=me.attributes.new('oid','INT','FACE'); a.data.foreach_set('value',np.full(len(fs),9999,np.int32)); o=link(bpy.data.objects.new('probes',me)); return o,c
def finish(name,res=None,soft=()):
    reset(); t=time.time(); z=getattr(zones,name)(); res=res or z.res; names=[o.name for o in z.o]; nc=[i for i in z.nc]; sf=[i for i,o in enumerate(z.o) if o.name in soft or o.get('soft',0)]
    o=join(name,z.o); n=6*z.probe[6]*z.probe[7]*z.probe[8]; rows=((n+res//4-1)//(res//4))*4+4; dn=lm_unwrap(o,res,reserve=rows,soft=sf)
    po,c=probes(z,res,rows); bpy.ops.object.select_all(action='DESELECT'); po.select_set(True); o.select_set(True); bpy.context.view_layer.objects.active=o; bpy.ops.object.join(); o=bpy.context.view_layer.objects.active; o.name=name
    export(name,o); g=np.load(f'{OUT}/{name}_geo.npz',allow_pickle=True)
    objs=[o]
    if z.k.c: z.k.save(f'{OUT}/{name}_cast.npz')
    if z.s.c: z.s.save(f'{OUT}/{name}_soup.npz'); objs.append(z.s.blender(name+'_soup'))
    pack.dump(ROOT+f'/geo/{name}.npz',objs+z.x,dict(bake=name,res=res,keys=z.keys,light=z.light,refs=z.refs))
    meta=dict(name=name,res=res,rows=rows,nc=nc,probe=z.probe,keys=z.keys,light=z.light,refs=z.refs,trees=getattr(z,'trees',[]),plates=z.plates,density=dn,objs=names); pickle.dump(meta,open(f'{OUT}/{name}_meta.pkl','wb')); print('FINISH',name,'probes',c,'rows',rows,round(time.time()-t,1),'s')
if __name__=='__main__':
    for n in sys.argv[1:]: finish(n)

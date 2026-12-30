# the camera of every frame on the list, exactly as job.py sets it: cams/<set>/<key>.npy and .json. so a frame that comes from another machine needs only its picture
import sys,json,os; sys.path.insert(0,'/home/claude/og/film/bl')
import shots; from shots import *
for it in json.load(open('/home/claude/og/film/todo3.json')):
    n=it['name']; o_='/home/claude/og/film/cams3/'+n+'/'; os.makedirs(o_,exist_ok=True)
    for k in it['keys']:
        shot,t=(it['shot'],float(k)) if 'shot' in it else ('bay%s'%k,0.)
        p,d,f,*sv=cams(shot,t); ov=it.get('ov',1.); f=2*math.degrees(math.atan(math.tan(math.radians(f)/2)*ov)); s=(sv[0] if sv else 0)/ov; o=cam(p,Vector(p)+d,f,0.,(0,s)); bpy.context.view_layer.update()
        np.save(o_+k+'.npy',np.array(o.matrix_world)); json.dump(dict(f=math.tan(math.radians(f)/2),s=s),open(o_+k+'.json','w')); bpy.data.objects.remove(o)
print('CAMS')

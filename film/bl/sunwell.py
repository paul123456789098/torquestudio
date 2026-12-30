# where should the sun stand for the climb: -- el,az el,az ... : t,t,t
import sys; sys.path.insert(0,'/home/claude/og/film/bl')
import shots; from shots import *
a=sys.argv[sys.argv.index('--')+1:]; W=int(a[0]); ts=[float(x) for x in a[1].split(',')]
for q in a[2:]:
    shots.SUN['well']=tuple(float(x) for x in q.split(',')); sc=setup(W,round(W*827/1512/2)*2,10,.10); reset(); build('well',False); garden('well',True)
    for t in ts:
        p,d,f,*sv=cams('well',t); o=cam(p,Vector(p)+d,f,0.,(0,sv[0] if sv else 0)); render('/tmp/sw/%s_%.3f.exr'%(q.replace(',','_'),t),False); bpy.data.objects.remove(o)

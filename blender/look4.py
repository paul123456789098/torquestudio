exec(compile(open(SRC0+'/scene.py').read(),'scene','exec'))
def strip(name,loc,size,tgt,s,c): 
    l=bpy.data.lights.new(name,'AREA'); l.shape='RECTANGLE'; l.size,l.size_y=size; l.energy=s; l.color=c; o=link(bpy.data.objects.new(name,l)); o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
clear(); M=materials(); wheel(M); table(M); studio(M,keys=False,amb=.8); world()
octa('key',(-1.15,.95,1.02),1.15,(0,0,.05),21); octa('top',(.40,-.02,1.95),.80,(0,-.2,0),7.5)
strip('warm',(1.9,.9,.55),(.12,1.4),(0,0,.1),60,(1,.62,.28)); strip('pink',(-2.1,-.7,.7),(.14,1.6),(0,-.3,.05),22,(1,.10,.36))
RX,RY,SP=1512,827,96
for k,(e,D,ty,tz,ln,ex) in dict(A=(22,1.62,-.10,.17,35,-.45),B=(18,1.62,-.05,.20,35,-.45),C=(24,1.50,-.10,.18,31,-.45)).items():
    e=math.radians(e); cam=camera((0,-D*math.cos(e),.05+D*math.sin(e)),(0,ty,tz),ln,2.4,D-.04); render('look4_'+k,RX,RY,SP,ex)

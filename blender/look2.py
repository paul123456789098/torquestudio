
exec(compile(open(SRC0+'/scene.py').read(),'scene','exec'))
def strip(name,loc,size,tgt,s,c): 
    l=bpy.data.lights.new(name,'AREA'); l.shape='RECTANGLE'; l.size,l.size_y=size; l.energy=s; l.color=c; o=link(bpy.data.objects.new(name,l)); o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
V=dict(
 A=dict(key=((-.95,1.25,1.05),1.15,(0,0,.05),26),top=((.12,-.10,2.05),.95,(0,-.2,0),5.0),warm=60,pink=26,exp=-.2),
 B=dict(key=((.0,1.55,1.25),1.35,(0,0,.05),20),top=((-.25,-.55,2.2),.9,(0,-.5,0),7.0),warm=40,pink=40,exp=-.2),
 C=dict(key=((-1.25,.55,.95),1.15,(0,0,.05),24),top=((.45,.25,1.9),.8,(0,-.2,0),6.0),warm=80,pink=0,exp=-.2))
for k,v in V.items():
    clear(); M=materials(); wheel(M); table(M); studio(M,keys=False,amb=.55); world()
    octa('key',v['key'][0],v['key'][1],v['key'][2],v['key'][3]); octa('top',v['top'][0],v['top'][1],v['top'][2],v['top'][3])
    if v['warm']: strip('warm',(1.9,.9,.55),(.12,1.4),(0,0,.1),v['warm'],(1,.62,.28))
    if v['pink']: strip('pink',(-2.1,-.7,.7),(.14,1.6),(0,-.3,.05),v['pink'],(1,.10,.36))
    e=math.radians(26); D=2.18; camera((0,-D*math.cos(e),.05+D*math.sin(e)),(0,-.235,.03),54,4.0,D-.1); render('look2_'+k,1512,827,96,v['exp'])

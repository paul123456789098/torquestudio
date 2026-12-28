exec(compile(open(SRC0+'/scene.py').read(),'scene','exec'))
def strip(name,loc,size,tgt,s,c): 
    l=bpy.data.lights.new(name,'AREA'); l.shape='RECTANGLE'; l.size,l.size_y=size; l.energy=s; l.color=c; o=link(bpy.data.objects.new(name,l)); o.location=loc; o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
RX,RY,SP=1512,827,96
VV=dict(
 A=dict(key=((-.92,1.10,.98),.98,(.02,.02,.06),24),top=((.22,-.32,1.50),.56,(0,-.22,0),15),warm=70,pink=14),
 B=dict(key=((-1.35,.35,.80),.95,(.02,.02,.06),20),top=((.30,.42,1.55),.60,(0,-.10,0),19),warm=110,pink=0),
 C=dict(key=((.10,1.45,.92),1.05,(0,.02,.06),21),top=((-.30,-.40,1.45),.52,(0,-.22,0),14),warm=60,pink=50))
for k,v in VV.items():
    clear(); M=materials(); wheel(M); table(M); studio(M,keys=False,amb=.62); world()
    octa('key',*v['key']); octa('top',*v['top'])
    if v['warm']: strip('warm',(1.9,.9,.55),(.12,1.4),(0,0,.1),v['warm'],(1,.62,.28))
    if v['pink']: strip('pink',(-2.1,-.7,.7),(.14,1.6),(0,-.3,.05),v['pink'],(1,.10,.36))
    e,D,ty,tz,ln,ex=(22,1.86,-.155,.085,42,-.35); e=math.radians(e); cam=camera((0,-D*math.cos(e),.05+D*math.sin(e)),(0,ty,tz),ln,1.15,D-.04); render('look7_'+k,RX,RY,SP,ex)

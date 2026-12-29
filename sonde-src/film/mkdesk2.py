# desk.py -> desk2.py: the same desk with large print, six services, keys that light up
s=open('desk.py').read()
def r(a,b,n=1):
    global s
    assert a in s,(a[:60]); s=s.replace(a,b,n)
r("# POLICY: an old control desk","# POLICY, large print: an old control desk")
r("SVC=['edge','gateway','checkout-api','auth','cart','pricing','receipts','payments','ledger-db']; DY,DZ,TILT=6900,985,50.","SVC=['edge','auth','cart','checkout','payments','ledger']; DY,DZ,TILT=6900,985,50.; TZ=-84.")
r("TX=[-376+66*i for i in range(9)]; KX=(318,-86)","TX=[-344+98*i for i in range(6)]; KX=(322,-92)")
r("W,H=920,392;","W,H=920,350;")
r("[circ(7.4,x,-74,40) for x in TX]+[circ(4.6,x+25,-52,28) for x in TX]","[circ(7.4,x,TZ,40) for x in TX]+[circ(6.6,x+31,TZ+20,32) for x in TX]")
r("G.add(box(W-20,.5,1.1,0,1,(0,-.1,-2)),'ink')","G.add(box(W-44,.5,1.6,0,1,(0,-.1,6)),'ink')")
s=s.replace("(x,0,-74)","(x,0,TZ)").replace("tr(x,0,-74)","tr(x,0,TZ)").replace("tr(x,-8.4,-74)","tr(x,-8.4,TZ)").replace("(x+25,0,-52)","(x+31,0,TZ+20)")
r("lathe([(6.4,0),(6.4,-1.8),(5.6,-2.6),(4.6,-2.6)],36","lathe([(9.,0),(9.,-1.9),(8.2,-2.8),(6.7,-2.8)],36"); r("lathe([(4.6,-1.6),(3.4,-3.6),(1.6,-4.6),(0,-4.8)],32","lathe([(6.7,-1.8),(5.2,-4.4),(2.6,-5.8),(0,-6.1)],32")
r("G.add(box(29.6,20,59.6,2.6,4,(0,0,0)),'cap')","G.add(box(29.6,20,59.6,2.6,4,(0,0,0)),'capon' if p>.6 else 'cap')")
r("bm=box(15,1.2,3.4,.5,2,(0,-9.7,20)); G.add(bm,'slit' if p>.6 else 'bake'); ","")
r("q=label(str(k),12.5,0,0,'inkd','SG600.ttf','CENTER')","q=label(str(k),18.5,0,0,'inkd','SG600.ttf','CENTER')"); r("Vector((0,-10.08,-21))","Vector((0,-10.08,-6.5))")
r("surf('cap',(.70,.67,.585)","surf('cap',(.33,.315,.28)")
r("emit('lampon'","lit('capon',(.86,.82,.72),g_.get('CAPK',1.5)); emit('lampon'")
r("surf('enamel',(.70,.088,.010),.30,smudge=.09,scr=.55,dust=.22,finger=.30","surf('enamel',(.80,.068,.008),.31,smudge=.03,scr=.07,dust=.01,finger=.12")
r("def label(","def lit(name,col,k):\n    \"\"\"a key with a lamp inside: brighter in the middle, milky\"\"\"\n    m,g,o=new(name); c=g('ShaderNodeTexCoord',out=3); q=g('ShaderNodeSeparateXYZ',{0:c}); d=g.m('ADD',g.m('POWER',g.m('MULTIPLY',(q,0),4.2),2.),g.m('POWER',g.m('MULTIPLY',(q,2),2.0),2.)); f=g.ramp(d,1.3,0.,.45,1.); s=tex(g,'smudge',c,160); p=g('ShaderNodeBsdfPrincipled',{'Base Color':(*col,1),'Roughness':g.m('ADD',.28,g.m('MULTIPLY',s,.12)),'Emission Color':(1.,.86,.64,1),'Emission Strength':g.m('MULTIPLY',f,k)}); g.put(o,'Surface',p); return m\ndef label(")
r("[label('Hours when Sonde may act',18,HX0-15,126,font='SG600.ttf'),label('Services it may roll back',18,HX0-15,-27+1,font='SG600.ttf'),label('Night policy',18,W/2-46,126,font='SG600.ttf',al='RIGHT'),label('Acts',18,KX[0]+40,KX[1]+34,font='SG600.ttf'),label('Asks',18,KX[0]-40,KX[1]+34,font='SG600.ttf',al='RIGHT')]+[label(n,12.6,x,-124,font='SG600.ttf',al='CENTER') for n,x in zip(SVC,TX)]","[label('Hours when Sonde may act',26,HX0-15,118,font='SG600.ttf'),label('Services it may roll back',26,HX0-15,-30,font='SG600.ttf'),label('Acts',26,KX[0]+34,KX[1]+36,font='SG600.ttf'),label('Asks',26,KX[0]-34,KX[1]+36,font='SG600.ttf',al='RIGHT')]+[label(n,23.,x,-149,font='SG600.ttf',al='CENTER') for n,x in zip(SVC,TX)]")
r("surf('ink',(.78,.755,.69)","surf('ink',(.93,.91,.85)")
# the camera comes closer
r("A=dict(x=g_.get('X',0),y=5570,z=1590,mm=40,f=4.5,shift=(0,.088),look=(0,6900,985))","A=dict(x=g_.get('X',0),y=5520,z=1640,mm=50,f=6.3,shift=(0,.118),look=(0,6900,985))")
r("g_.get('CROP',(.10,.90,.0,.62))","g_.get('CROP',(.02,.98,.0,.66))")
s=s.replace('finger=.12,tile=260,orange=.35','finger=.05,tile=360,orange=.06')
s=s.replace("sx*(W/2-20),0,sz*(H/2-20)","sx*(W/2-18),0,sz*(H/2-18)")
open('desk2.py','w').write(s)
s=open('desk2.py').read()
a=s.index("if RUN1:\n"); b=s.index("    out=g_.get('OUT')",a)
s=s[:a]+'''def stage():
    """a dark floor, a far wall with one tall window that only shines on the floor"""
    surf('floorq',(.030,.031,.034),.34,smudge=.13,dust=.08,scr=.10,tile=2300,var=.16,dcol=(.12,.12,.12)); surf('wallq',(.020,.021,.024),.8,tile=2600)
    G=Group('stage'); G.add(box(30000,24000,20,0,1,(0,14000,-10)),'floorq'); G.add(box(30000,40,12000,0,1,(0,21000,6000)),'wallq'); G.build()
if RUN1:
    lite=g_.get('LITE',0); reset(); racks.mats(); bedset.mats(); surf('print',(.82,.81,.76),.6); dmats(); stage(); pedestal(); c0=Vector((0,DY-10,DZ))
    K=[area((-420,6150,3700),(-20,DY+10,DZ),(1100,700),g_.get('KEY',900.),(1.,.95,.88),math.radians(64))]; group('sun',K); group('sky',[area((1500,4300,2300),c0,(1500,1200),g_.get('SKY',300.),(.74,.86,1.),math.radians(110)),area((300,20800,5200),(0,7000,0),(2600,6000),g_.get('WIN',5200.),(.62,.78,1.))])
    A=dict(mm=50,f=6.3,d=g_.get('kD',1745.),el=g_.get('kEL',27.5),shift=(0,g_.get('kSH',.080)),up=g_.get('kUP',0.)); e=math.radians(A['el']); T=Vector((0,DY,DZ)); P=T+Vector((0,-math.cos(e),math.sin(e)))*A['d']; o=lens(tuple(P),tuple(T),A['mm'],A['f'],(0,DY-20,DZ-30),A['shift'])
'''+s[b:]
open('desk2.py','w').write(s)

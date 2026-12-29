# the documents of one question, side by side on the desk in the morning
TILE=1512.; X0=-300.
def docs():
    d=Desk(-360,5760,-120,960,seed=21,folds=20,amp=.75); st=stock(); s2=stock('card',(.83,.815,.775),.7); O=[]
    d.sheet(-520,-70,2040,1010,.0,st,.5,3,.05,'head',.17,flat=.25,creases=(('x',3.2,.62,13.),('y',-3.1,.40,9.)))
    d.sheet(1650,64,620,700,-1.2,st,.9,5); d.sheet(2440,120,640,570,.9,s2,.5,8,.04); d.sheet(3214,54,480,720,-.7,st,.9,11); d.sheet(3800,140,540,540,1.6,st,.8,14)
    marker((2322/PX,-330/PX,d.z(2330/PX,-340/PX)+.72),(math.radians(-91),0,math.radians(-9)))
    for i,(x,y,k,r) in enumerate(((3300,640,1,.4),(3352,662,1,1.2),(3318,694,0,0),(3392,626,0,1),(3380,700,1,2.1),(3448,668,0,.3),(3436,712,1,.1),(3260,704,0,2.))): pill(x/PX,-y/PX,d.z(x/PX,-y/PX)+.10,k,r,math.radians([0,4,0,-5,0,3,0,0][i]))
    z=1.0; P=[(3010,-160,1.4),(3060,-40,.9),(3140,40,.75),(3160,160,.7),(3116,300,.72),(3132,470,.75),(3150,640,.7),(3118,756,.7)]; stethoscope([(x/PX,-y/PX,q+d.z(x/PX,-y/PX)*.7) for x,y,q in P],(3066/PX,-800/PX),math.radians(62),1.0)
    cup(4566/PX,-176/PX,d.z(4566/PX,-176/PX)+.03,rot=math.radians(-128))   # the coffee that stands on the books a moment later
    d.cloth(cloth('drape',srgb('#2f79b8'),.062,sheen=.18,bumpk=.7,wear=0.,rough=.92,dust=.03))
    cx=2600/PX; [bpy.context.view_layer.lightgroups.add(name=g) for g in ('sun','sky')]; sun((cx,-10),36,131,1.15); k=area((cx,-10,90),(cx,-10,0),(150,60),60000,(.72,.86,1.),'sky'); k.visible_glossy=False; room(); return d
def tile(k): return above(X0+TILE*(k+.5),413.5)

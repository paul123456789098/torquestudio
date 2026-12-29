# the documents of one question, side by side on the desk in the morning
TILE=1512.; X0=-300.
def docs():
    d=Top(-360,5900,-120,960); st=sheetmat(); s2=sheetmat('card',(.86,.853,.83),.05)
    d.paper(-520,-70,2040,1010,.0,st,.5,3,wave=.10,corners=(.2,.9,1.1,.2))
    d.paper(1660,40,920,746,-.3,st,.5,5,corners=(.10,.55,.95,.35),under=2); q=d.at(-10.93,8.76); staple(q[0],q[1],q[2],math.radians(42))
    d.paper(2710,80,860,660,.12,s2,.4,8,wave=.03,corners=(.25,.12,.20,.55))
    d.paper(3770,40,800,746,-.25,st,.5,11,corners=(.6,.25,.12,.7),creases=(('y',3.15,.10,3.4),('y',-3.05,.07,3.2)))
    d.paper(4670,96,700,640,.2,st,.6,14,corners=(.35,.2,1.0,.15),under=1,lifts=((6.1,8.0,.10,1.5),)); q=d.at(6.1,8.0); clip(q[0],q[1],q[2],math.radians(-3.5))
    marker((2646/PX,-660/PX,d.z(2646/PX,-600/PX)+.72),(math.radians(-90.6),0,math.radians(-3)))
    for i,(x,y,k,r) in enumerate(((4300,750,0,.4),(4354,722,1,1.15),(4382,757,1,.25),(4428,734,0,0.),(4462,759,0,1.),(4486,720,1,2.05),(4532,748,1,.5))): pill(x/PX,-y/PX,d.z(x/PX,-y/PX)+.01,k,r,math.radians([0,2,0,0,0,-2,0][i]))
    P=[(3556,-190,1.9),(3604,-70,1.1),(3700,40,.60),(3722,160,.50),(3658,290,.49),(3640,396,.52)]; H=[(x/PX,-y/PX,max(q,d.z(x/PX,-y/PX)+.49)) for x,y,q in P]+[(3664/PX,-500/PX,.72),(3668/PX,-590/PX,.83)]; stethoscope(H,(3666/PX,-704/PX),math.radians(88.6),.97,math.radians(-100))
    cup(5548/PX,-236/PX,.0,rot=math.radians(-118))   # the coffee that stands on the books a moment later
    d.table(wood()); cx=2700/PX; [bpy.context.view_layer.lightgroups.add(name=g) for g in ('sun','sky')]; s_=sun((cx,-10),38,131,1.15,None,228.,3000.); s_.data.energy*=204.; k=area((cx+22,10,125),(cx+22,-10,0),(460,130),255000,(.78,.89,1.),'sky'); k.visible_glossy=False; window(5548/PX-17,-236/PX+19,24,30); world('interior',5.4,1.6); bpy.context.scene.world.lightgroup='sky'; return d
def tile(k): return above(X0+TILE*(k+.5),413.5)

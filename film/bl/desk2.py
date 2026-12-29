# the same desk late in the evening, seen from above: four journals, then the letter about why, with prints and the last sip of the coffee
TILE=1512.; TH_=TILE*9/16
def photo():
    s=N('photo'); uv=s.attr('uv0').outputs['Vector']; f=s.noise(uv,3.,3,.5); p=s.set(s.n('BsdfPrincipled'),Base_Color=(.87,.865,.85,1),Roughness=.20,Normal=s.bump(f,.03,.04)); p.inputs['Specular IOR Level'].default_value=.4; return s.end(p.outputs[0])
def gloss():
    s=N('gloss'); uv=s.attr('uv0').outputs['Vector']; f=s.noise(uv,1.2,3,.5); p=s.set(s.n('BsdfPrincipled'),Base_Color=(.86,.855,.84,1),Roughness=.32,Normal=s.bump(f,.04,.06)); p.inputs['Specular IOR Level'].default_value=.4; return s.end(p.outputs[0])
JX=[249,587,925,1263]; JR_=[-.9,.7,-.6,1.]
def desk2():
    d=Top(-60,1570,-120,3680); st=sheetmat('letter',(.875,.862,.83)); ph=photo(); gl=gloss()
    for k in range(4): journal(d,JX[k]-155,330,310,428,JR_[k],.62,gl,60+k*7,'j%d'%k)
    d.paper(94,900,910,660,-.3,st,.5,5,corners=(.15,.25,.75,.5),under=1); d.paper(898,952,522,322,1.4,ph,.5,6,wave=.02,corners=(.15,.55,.30,.25),base=d.z(950/PX,-1100/PX)+.02)
    d.paper(452,1640,966,1140,.25,st,.5,7,corners=(.45,.2,.9,.2),under=2); d.paper(94,1690,316,352,-1.6,ph,.5,8,wave=.02,corners=(.5,.2,.35,.15)); d.paper(100,2070,316,352,1.2,ph,.5,9,wave=.02,corners=(.2,.45,.2,.4)); d.paper(94,2890,880,530,-.25,st,.5,10,corners=(.6,.2,.3,.7)); d.paper(900,2984,520,325,1.2,ph,.5,11,wave=.02,corners=(.2,.55,.4,.2),base=d.z(940/PX,-3100/PX)+.02)
    marker((1040/PX,-1594/PX,d.z(1250/PX,-1460/PX)+.72),(math.radians(-90.6),0,math.radians(-90+33)))
    sip(256/PX,-2596/PX,.0,rot=math.radians(-60))   # the same cup, drunk up by now
    d.table(wood()); [bpy.context.view_layer.lightgroups.add(name=g) for g in ('sun','sky')]
    # the lamp stands to the right: no shadow falls on the letters
    s=sun((756/PX,-1720/PX),50,24,1.15,kelvin(4300),36.,700.); s.data.energy*=11.1; k=area((756/PX,-43,100),(756/PX,-43,0),(60,124),66000,(.66,.82,1.),'sky'); k.visible_glossy=False; world('interior',5.4,.8); bpy.context.scene.world.lightgroup='sky'; return d
def tile2(k): return above(756,TH_*(k+.5)-10)

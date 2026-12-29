# the same desk late in the evening, seen from above: four journals, then the letter about why, with prints and the empty cup
TILE=1512.; TH_=TILE*9/16
def photo():
    s=N('photo'); uv=s.attr('uv0').outputs['Vector']; f=s.noise(uv,3.,3,.5); p=s.set(s.n('BsdfPrincipled'),Base_Color=(.86,.855,.84,1),Roughness=.22,Normal=s.bump(f,.05,.05)); p.inputs['Specular IOR Level'].default_value=.45; return s.end(p.outputs[0])
def gloss():
    s=N('gloss'); uv=s.attr('uv0').outputs['Vector']; f=s.noise(uv,1.2,3,.5); p=s.set(s.n('BsdfPrincipled'),Base_Color=(.83,.825,.81,1),Roughness=.30,Normal=s.bump(f,.10,.10)); p.inputs['Specular IOR Level'].default_value=.45; return s.end(p.outputs[0])
JX=[242,582,922,1262]; JR_=[-2.6,1.8,-1.4,2.8]
def desk2():
    d=Desk(-60,1570,-120,3520,seed=33,folds=16,amp=.7); st=stock(); ph=photo(); gl=gloss()
    for k in range(4):   # journals: a soft block under a bent cover, the back slightly proud
        x,y,w,h=JX[k]-146,300,292,392
        d.slab(x,y,w,h,JR_[k],.34,plain('jp',(.78,.76,.71),.8)); d.sheet(x-2,y-2,w+5,h+4,JR_[k]+[.3,-.25,.2,-.3][k],gl,.55,60+k*7,.03,'j%d'%k,.25)
    d.sheet(120,960,880,620,-.5,st,.8,5); d.sheet(922,1050,560,345,2.4,ph,.8,6); d.sheet(430,1640,900,1010,.6,st,.9,7); d.sheet(84,1700,300,372,-3.,ph,.9,8); d.sheet(116,2132,300,372,2.2,ph,.9,9); d.sheet(120,2724,860,470,-.8,st,.8,10); d.sheet(908,2796,520,325,1.9,ph,.9,11)
    marker((1428/PX,-1990/PX,d.z(1428/PX,-1990/PX)+.72),(math.radians(-91),0,math.radians(14)))
    cup(40/PX,-2615/PX,d.z(40/PX,-2615/PX)+.03,rot=math.radians(4),empty=True)   # the same cup, drunk up by now
    d.cloth(cloth('drape',srgb('#27669f'),.062,sheen=.18,bumpk=.7,wear=0.,rough=.92,dust=.03)); [bpy.context.view_layer.lightgroups.add(name=g) for g in ('sun','sky')]
    for i in range(4): pass
    s=sun((756/PX,-1690/PX),36,57,1.15,kelvin(3300),30.,420.); s.data.energy*=4.; k=area((756/PX,-42,100),(756/PX,-42,0),(60,120),60000,(.52,.72,1.),'sky'); k.visible_glossy=False; room(); return d
def tile2(k): return above(756,TH_*(k+.5)-10)

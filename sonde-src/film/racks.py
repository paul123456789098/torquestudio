# racks for the hall: black open frames, mixed equipment, messy cables. Front looks to -Y, origin on the floor under the middle of the front. mm
from fx import *
import rack, random
UU=44.45; RW,RD,RHT=600,1000,2080; ZU=70
def mats():
    surf('frame',(.016,.017,.019),.40,smudge=.10,dust=.55,scr=.5,finger=.12,tile=420,orange=.5,edge=.35,ecol=(.10,.10,.10))
    surf('blade',(.43,.44,.44),.40,smudge=.09,dust=.35,scr=.35,finger=.16,tile=360,orange=.55,edge=.25)
    surf('blackface',(.022,.023,.025),.36,smudge=.12,dust=.5,scr=.55,finger=.20,tile=300,orange=.5,edge=.35,ecol=(.12,.12,.12))
    surf('dark',(.014,.015,.017),.55,dust=.5); surf('graphite',(.030,.032,.036),.42,smudge=.12,dust=.45,scr=.4,finger=.15,orange=.4)
    surf('steel',(.60,.60,.59),.30,1,smudge=.13,scr=.7,dust=.2,finger=.12); surf('alu',(.74,.74,.73),.30,1,smudge=.12,scr=.8,dust=.2,finger=.14)
    surf('orange',(.80,.10,.012),.34,smudge=.08,scr=.4,dust=.25,finger=.12); surf('rubber',(.012,.012,.012),.7,dust=.6); surf('port',(.030,.031,.033),.42,dust=.4); surf('post',(.020,.021,.024),.42,dust=.4,scr=.4)
    surf('ceramic',(.72,.70,.64),.28); surf('label',(.78,.77,.72),.55,smudge=.08,dust=.3); surf('yellow',(.33,.33,.32),.46,smudge=.1,dust=.5,scr=.3); surf('busway',(.62,.63,.64),.34,1,smudge=.14,scr=.6,dust=.4)
    for n,c,k in(('ledw',(.75,.88,1.),9),('ledb',(.08,.30,1.),12),('ledg',(.10,1.,.32),7),('leda',(1.,.40,.05),7)): emit(n,c,k)
    emit('led',(.42,1.,.70),6); surf('shell',(.42,.41,.39),.5,smudge=.08,dust=.3)
    cable('cblack',(.018,.018,.020)); cable('cgrey',(.17,.18,.19)); cable('cblue',(.030,.085,.26)); cable('corange',(.80,.13,.012)); cable('cwhite',(.60,.59,.55)); cable('cyellow',(.75,.44,.04))
    glow()
WAVE={}
def glow():
    """the light behind the honeycombs: off at night, orange where the wave has passed. The wave runs along world Y"""
    m,g,o=new('diff'); ge=g('ShaderNodeNewGeometry',out=0); y=g('ShaderNodeSeparateXYZ',{0:ge},out=1); a=g('ShaderNodeValue'); b=g('ShaderNodeValue'); k=g('ShaderNodeValue'); a.outputs[0].default_value=1e6; b.outputs[0].default_value=60; k.outputs[0].default_value=0; WAVE.update(a=a,b=b,k=k)
    r=g('ShaderNodeObjectInfo',out=5); w=g('ShaderNodeMapRange',{'Value':y,'From Min':(g.m('SUBTRACT',a,b),0),'From Max':(g.m('ADD',a,b),0)},interpolation_type='SMOOTHSTEP'); f=g.m('ADD',.45,g.m('MULTIPLY',r,.75)); lp=g('ShaderNodeLightPath'); e=g.m('MULTIPLY',g.m('MULTIPLY',g.m('MULTIPLY',w,k),f),g.m('MAXIMUM',(lp,0),(lp,3)))
    p=g('ShaderNodeBsdfPrincipled',{'Base Color':(.02,.02,.02,1),'Roughness':.6,'Emission Color':(1.,.17,.012,1),'Emission Strength':e}); g.put(o,'Surface',p); m.cycles.emission_sampling='NONE'
def swap(o,a,b,name):
    q=o.copy(); q.data=o.data.copy(); q.name=name
    for i,s in enumerate(q.data.materials):
        if s and s.name==a: q.data.materials[i]=MATS[b]
    return link(q)
def ears(G,h):
    for sx in(1,-1):
        for zz in ([h/2] if h<60 else [13,h-13]): G.add(cyl(4.6,2.4,.5,20,'Y',(sx*232.5,-1.0,zz)),'steel')
def body(G,h,d=680,m='dark'): G.add(box(438,d,h-1.4,.6,1,(0,d/2+2,h/2)),m)
def drives():
    """2U with twelve drive trays"""
    G=Group('drv'); h=2*UU-.8; G.add(plate([rr(482.6,h,1.2,0,h/2,3)]+[rr(103,26,1,(c-1.5)*105.5,14+r*29.2+1,2) for c in range(4) for r in range(3)],3,.4,1),'blackface'); rnd=random.Random(3)
    for c in range(4):
        for r in range(3):
            x=(c-1.5)*105.5; z=15+r*29.2; G.add(box(101.5,8,24.6,.8,2,(x,5.2+rnd.uniform(-.5,.4),z)),'graphite'); G.add(plate([rr(60,17,1,x+14,z,2)]+[rr(3.2,14,1.2,x-12+k*5.3,z,2) for k in range(10)],2,.3,1,'XZ',(0,.2,0)),'blackface')
            G.add(box(26,3.2,9,.8,2,(x-32,-.4,z)),'alu'); G.add(box(7,1.2,9,.6,1,(x-47,.4,z)),'orange')
            for k,ml in((0,'ledg'),(1,'ledb')): G.add(cyl(.9,.8,.2,8,'Y',(x+48,.4,z+4-k*7)),ml if rnd.random()<.8 else 'graphite')
    ears(G,h); body(G,h); return G.build()
def switch(ports=48,name='sw',m='blackface'):
    G=Group(name); h=UU-.8; X=[-196+i*(392/(ports//2-1)) for i in range(ports//2)]; Z=(13,30.5)
    G.add(plate([rr(482.6,h,1.2,0,h/2,3)]+[rr(12.4,10.6,.6,x,z,2) for x in X for z in Z],3,.4,1),m); G.add(box(420,14,34,0,1,(0,10,h/2)),'dark'); rnd=random.Random(ports)
    for x in X:
        for z in Z: G.add(box(8,1,1,0,1,(x,4.6,z+3.4)),'alu')
        for dx in(-3.4,3.4): G.add(box(2.2,.7,1.0,.2,1,(x+dx,-.2,40.4)),rnd.choice(['ledg','ledg','ledg','ledb','leda','graphite']))
    G.add(box(30,.5,7,.2,1,(-222,-.3,8)),'label'); ears(G,h); body(G,h,420); return G.build(),[(x,z) for x in X for z in Z]
def blank(n,vent=True):
    G=Group(f'blank{n}'); h=n*UU-.8; H=[rr(150,3.4,1.6,cx,h/2+(k-(4*n-2)/2)*6.2,3) for cx in(-160,0,160) for k in range(4*n-1)] if vent else []
    G.add(plate([rr(482.6,h,1.2,0,h/2,3)]+H,2.4,.4,1),'blackface'); ears(G,h); G.add(box(436,2,h-4,0,1,(0,30,h/2)),'dark'); return G.build()
def manager():
    G=Group('mgr'); h=UU-.8; G.add(plate([rr(482.6,h,1.2,0,h/2,3)],2.4,.4,1),'blackface')
    for x in(-190,-95,0,95,190): G.add(tube([(x,0,h/2+16),(x,-34,h/2+16),(x,-44,h/2+8),(x,-44,h/2-8),(x,-34,h/2-16),(x,0,h/2-16)],2.6,10),'blackface')
    ears(G,h); return G.build()
def frame():
    G=Group('frame'); H=RHT
    for sx in(1,-1):
        x=sx*(RW/2-14); holes=[rr(9.5,9.5,.8,sx*(241),ZU+7+k*UU/3+UU/6,1) for k in range(126)]
        G.add(plate([rr(34,H-90,1.5,sx*243,H/2,2)]+holes,2.4,.3,1,'XZ',(0,1.2,0)),'post')
        for y in(12,RD-12): G.add(box(28,24,H,1.6,2,(x,y,H/2)),'frame')
        for z in(20,H-20,H*.36,H*.68): G.add(box(20,RD-40,34,1.2,1,(x,RD/2,z)),'frame')
        G.add(box(24,90,H-110,1.5,1,(sx*276,58,H/2)),'frame')
        for k in range(26): G.add(box(20,34,5,1.6,1,(sx*272,-4,120+k*72)),'frame')          # fingers of the side cable manager
    for z in(22,H-22):
        for y in(12,RD-12): G.add(box(RW-30,24,40,1.6,2,(0,y,z)),'frame')
    G.add(plate([rr(RW-20,RD-20,2,0,RD/2,2)]+[rr(150,90,10,cx,RD*.72,4) for cx in(-150,150)],1.8,.3,1,'XY',(0,0,H)),'frame')
    for sx in(1,-1):
        for y in(70,RD-70): G.add(cyl(22,30,2,16,'Z',(sx*240,y,14)),'steel')
    return G.build()
def cat(P,k=6):
    out=[]; P=[Vector(p) for p in P]
    for i in range(len(P)-1):
        p0=P[max(i-1,0)]; p1,p2=P[i],P[i+1]; p3=P[min(i+2,len(P)-1)]
        for j in range(k): t=j/k; out.append(.5*((2*p1)+(p2-p0)*t+(2*p0-5*p1+4*p2-p3)*t*t+(3*p1-p0-3*p2+p3)*t*t*t))
    out.append(P[-1]); return [tuple(p) for p in out]
def wires(rnd,taps):
    """patch leads: out of the port, a sagging bow to the nearest side, then up or down the side channel"""
    G=Group('wires%d'%rnd.randint(0,10**6))
    for x,z,mt,r in taps:
        s=1 if x+rnd.gauss(0,70)>0 else -1; out=rnd.uniform(28,62); sag=rnd.uniform(6,60)*(1+abs(s*250-x)/300); xe=s*(262+rnd.uniform(-8,16)); ye=-rnd.uniform(6,46); up=rnd.random()<.45; L=rnd.uniform(140,900); z2=max(90,min(RHT-60,z+(L if up else -L)))
        zm=z-sag; P=[(x,3,z),(x,-out*.55,z-1),(x+(xe-x)*.16,-out,z-sag*.45),(x+(xe-x)*.55,-out-rnd.uniform(-8,14),zm),(xe-s*24,ye-12,zm+rnd.uniform(-8,16)),(xe,ye,zm+(34 if up else -34)),(xe+rnd.uniform(-5,5),ye+rnd.uniform(-7,7),(zm+z2)/2),(xe+rnd.uniform(-6,6),ye+rnd.uniform(-8,8),z2)]
        G.add(tube(cat(P,5),r,7),mt); G.add(box(10,20,9,1.2,1,(x,-7,z)),'cwhite' if mt!='cblack' else 'cgrey')
    return G.build(angle=70)
KIT={}
def split(o,mt,name):
    """the glowing part of a unit becomes its own object, so that its light can be kept apart"""
    me=o.data; i=[k for k,m in enumerate(me.materials) if m and m.name==mt]
    if not i: return None
    i=i[0]; q=link(D.objects.new(name,me.copy())); 
    for ob,keep in((q,True),(o,False)):
        bm=bmesh.new(); bm.from_mesh(ob.data); bmesh.ops.delete(bm,geom=[f for f in bm.faces if (f.material_index==i)!=keep],context='FACES'); bm.to_mesh(ob.data); bm.free()
    return q
def kit():
    mats(); h=lib.D.collections.new('kit'); b=rack.blade(); b.name='srv'; KIT['srv']=(b,1); KIT['srvk']=(swap(b,'blade','blackface','srvk'),1); KIT['drv']=(drives(),2)
    s,P=switch(); KIT['sw']=(s,1); KIT['swP']=P; KIT['b1']=(blank(1),1); KIT['b2']=(blank(2,False),2); KIT['mgr']=(manager(),1); KIT['frame']=(frame(),0)
    for k in('srv','srvk'): KIT[k+'_g']=(split(KIT[k][0],'diff',k+'_g'),0)
    for k,v in KIT.items():
        if k=='swP': continue
        move([v[0]],h)
def make(seed,name=None,keep=None,calm=None):
    """one rack as a collection; keep=(u0,u1): units left free for a hero"""
    rnd=random.Random(seed); c=coll(name or f'rack{seed}'); f=KIT['frame'][0]
    def put(k,u):
        o=D.objects.new(f'{k}_{seed}_{u}',KIT[k][0].data); o.location=(rnd.uniform(-.6,.6)*U,rnd.uniform(-1.,1.)*U,(ZU+u*UU)*U); w=o.modifiers.new('wn','WEIGHTED_NORMAL'); w.keep_sharp=True; c.objects.link(o)
        if k+'_g' in KIT: q=D.objects.new(f'glow_{seed}_{u}',KIT[k+'_g'][0].data); q.location=o.location; c.objects.link(q)
    o=D.objects.new(f'fr_{seed}',f.data); c.objects.link(o); u=0; taps=[]
    plan=[]; mode=rnd.choice(['srv','mix','sto'])
    while u<42:
        if keep and keep[0]<=u<keep[1]: u=keep[1]; continue
        r=rnd.random()
        if mode=='srv': k='srv' if r<.62 else 'srvk' if r<.80 else 'b1' if r<.88 else 'sw' if r<.95 else 'mgr'
        elif mode=='sto': k='drv' if r<.55 else 'srvk' if r<.72 else 'b2' if r<.80 else 'sw' if r<.92 else 'mgr'
        else: k='srvk' if r<.34 else 'srv' if r<.52 else 'sw' if r<.72 else 'mgr' if r<.80 else 'drv' if r<.92 else 'b2'
        if calm and u>=calm: k='b2' if r<.5 else 'b1' if r<.8 else 'mgr'
        n=KIT[k][1]
        if u+n>42 or (keep and u<keep[0]<u+n): k,n='b1',1
        put(k,u)
        if k=='sw':
            mt=rnd.choice(['cblack','cblue','cgrey','cblue','corange']); den=rnd.uniform(.25,.8)
            for x,z in KIT['swP']:
                if rnd.random()<den: taps.append((x,ZU+u*UU+z,mt if rnd.random()<.86 else rnd.choice(['cblack','cyellow','corange','cwhite']),rnd.choice([2.6,2.6,3.0])))
        elif k in('srv','srvk') and rnd.random()<.28: taps.append((rnd.choice([197,210]),ZU+u*UU+31,rnd.choice(['cblack','cgrey','cblue']),2.4))
        u+=n
    if taps: w=wires(rnd,taps); move([w],c)
    return c

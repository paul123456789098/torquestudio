# Sonde rebuild: the rack. Front looks to -Y, x to the right, z up. mm in, dm out.
import os,sys
HERE=os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else os.path.expanduser('~/claude-blend/assets/re_sonde')
from lib import *
UU=44.45; Z0=65.4; SH_Z=36; NU=18; SH_H=NU*UU+58.8; SH_W=568; Y0=-12; DEPTH=640
SERV=['edge','gateway','checkout-api','auth','cart','pricing','receipts','payments']      # top to bottom, then ledger-db
SPAN=dict(zip(SERV+['ledger-db'],[4190,4184,4176,19,43,49,19,4040,3912]))
def uz(i): return Z0+i*UU                                   # bottom of unit i (0 = lowest)
BLADE_U={n:9-k for k,n in enumerate(SERV)}                   # edge = unit 9 ... payments = unit 2
BED_U=13; CLOCK_U=10
WIN=(170,Z0+13*UU+143,66,96)                                        # oval window in the right side: y, z, w, h
def materials():
    mat('shell',(.60,.59,.56),0,.52); mat('blade',(.50,.51,.51),0,.46); mat('dark',(.018,.02,.022),0,.6); mat('graphite',(.035,.038,.042),0,.42)
    mat('steel',(.62,.62,.61),1,.34); mat('alu',(.80,.80,.79),1,.30); mat('orange',(.88,.10,.012),0,.30); mat('rubber',(.012,.012,.012),0,.75)
    mat('port',(.05,.052,.055),0,.38); mat('post',(.022,.024,.027),0,.46); mat('ceramic',(.72,.70,.64),0,.25); mat('diff',(.02,.02,.02),0,.8); mat('led',(.8,.8,.8),0,.3); mat('glass',(.8,.8,.8),0,.05)
def shell():
    G=Group('shell'); cz=SH_Z+SH_H/2; W=SH_W; H=SH_H; r=34; f=16
    ring=[rr(W,H,r,0,cz,16),rr(516,SH_H-51,9,0,cz,8)]
    G.add(plate(ring,f,2.4,5,'XZ',(0,Y0,0)),'shell'); G.add(plate(ring,f,1.2,2,'XZ',(0,Y0+DEPTH-f,0)),'shell')
    a,b=Y0+f+.7,Y0+DEPTH-f-.7
    for sx in(1,-1):
        for sz in(1,-1):
            q=[(sx*(W/2-r)+sx*math.cos(math.radians(t))*r,cz+sz*(H/2-r)+sz*math.sin(math.radians(t))*r) for t in range(0,91,5)]
            q+=[(sx*(W/2-r)+sx*math.cos(math.radians(t))*(r-5),cz+sz*(H/2-r)+sz*math.sin(math.radians(t))*(r-5)) for t in range(90,-1,-10)]
            G.add(plate([q],b-a,.35,1,'XZ',(0,a,0)),'shell')
    # side panels: flush sheets with a shadow gap, slots, quarter-turn locks and, on the right, the oval window
    y0,y1=a,b; z0,z1=SH_Z+r+.8,SH_Z+H-r-.8; cy=(y0+y1)/2
    slots=[rr(118,5.2,2.55,cy+(c-1)*146,118+k*13.5,6) for c in range(3) for k in range(6)]
    locks=[(y0+22,z0+20),(y1-22,z0+20),(y0+22,z1-20),(y1-22,z1-20)]
    for sx in(1,-1):
        holes=list(slots)+[circ(7.4,p[0],p[1],28) for p in locks]
        if sx==1: holes.append(oval(WIN[2],WIN[3],WIN[0],WIN[1],72))
        bm=plate([rr(y1-y0,z1-z0,1.6,cy,(z0+z1)/2,3)]+holes,2.6,.7,2,'YZ',(W/2,0,0))
        G.add(bm,'shell',None if sx==1 else Matrix.Scale(-1,4,(1,0,0)))
        for y,z in locks:
            L=lathe([(0,.6),(5.8,.6),(6.6,0),(6.6,-4)],32,'X',(0,0,0),caps=False); G.add(L,'steel',tr(sx*(W/2-1.6),y,z)@(Matrix.Identity(4) if sx==1 else Matrix.Rotation(math.pi,4,'Z')))
            G.add(box(1.0,9.4,1.5,.2,1,(sx*(W/2-.9),y,z)),'dark')
    # window ring and glass on the right
    ro=oval(WIN[2]+13,WIN[3]+13,WIN[0],WIN[1],72); ri=oval(WIN[2]-3,WIN[3]-3,WIN[0],WIN[1],72)
    G.add(plate([ro,ri],5,1.5,4,'YZ',(W/2+2.6,0,0)),'alu')
    # top and bottom sheets
    x=W/2-r-.7
    G.add(plate([rr(2*x,y1-y0,1.6,0,cy,3),rr(320,64,10,0,cy+190,8)]+[circ(3.2,sx*(x-16),y,18) for sx in(1,-1) for y in(y0+16,y1-16)],2.6,.7,2,'XY',(0,0,SH_Z+H)),'shell')
    G.add(box(330,74,2,.2,1,(0,cy+190,SH_Z+H-5)),'rubber')
    for sx in(1,-1):
        for y in(y0+16,y1-16): G.add(screw(4.6,1.8,(sx*(x-16),y,SH_Z+H-1.6),'Z'),'steel',Matrix.Identity(4))
    G.add(box(2*x,y1-y0,2.6,.3,1,(0,cy,SH_Z+1.3)),'shell')
    # inside: liner, posts with threaded holes
    for sx in(1,-1): G.add(box(2,DEPTH-2*f-2,SH_H-48,0,1,(sx*259.5,Y0+DEPTH/2,cz)),'dark')
    for sz in(1,-1): G.add(box(518,DEPTH-2*f-2,2,0,1,(0,Y0+DEPTH/2,cz+sz*(SH_H/2-25))),'dark')
    G.add(box(518,2,SH_H-48,0,1,(0,Y0+DEPTH-f-3,cz)),'dark')
    for sx in(1,-1):
        G.add(plate([[(sx*p[0],p[1]) for p in rr(24,NU*UU+1,1,246,Z0+NU*UU/2,2)]]+[circ(2.7,sx*250.2,Z0+11.1+k*22.225,18) for k in range(NU*2)],2.4,.3,1,'XZ',(0,3.4,0)),'post')
        G.add(box(2.4,46,NU*UU,.2,1,(sx*257,27,Z0+NU*UU/2)),'post')
    # plinth and levelling feet
    G.add(box(506,560,15,1.2,2,(0,Y0+DEPTH/2,SH_Z-7)),'graphite')
    for sx in(1,-1):
        for y in(Y0+62,Y0+DEPTH-62):
            G.add(lathe([(21,0),(22.5,1.4),(22.5,8),(17,12),(9,13.5),(6,14),(6,24)],40,'Z',(sx*222,y,0)),'rubber'); G.add(lathe([(12,14),(12,20)],6,'Z',(sx*222,y,0)),'steel')
    return G.build()
def knurl(r,h,at,n=40):
    bm=bmesh.new(); A=[]
    prof=[(r*.86,0),(r*.98,-.5),(r,-.9),(r,-h+.9),(r*.98,-h+.5),(r*.84,-h)]
    for q,y in prof:
        A.append([bm.verts.new((math.cos(math.pi*i/n)*(q-(.34 if i%2 and abs(q-r)<.2*r and -h+.4<y<-.4 else 0))*U,y*U,math.sin(math.pi*i/n)*(q-(.34 if i%2 and -h+.4<y<-.4 else 0))*U)) for i in range(2*n)])
    m=2*n
    for a,b in zip(A,A[1:]):
        for i in range(m): bm.faces.new((a[i],a[(i+1)%m],b[(i+1)%m],b[i]))
    bm.faces.new(A[-1]); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bmesh.ops.translate(bm,vec=Vector(at)*U,verts=bm.verts); return bm
def ears(G,h,z=None):
    for sx in(1,-1):
        for zz in ([h/2] if h<60 else [14,h-14]):
            G.add(cyl(6.6,.8,.2,36,'Y',(sx*231.6,-.4,zz)),'steel'); G.add(knurl(5.2,6.4,(sx*231.6,-.7,zz)),'steel'); G.add(box(5.6,.9,1.1,.1,1,(sx*231.6,-6.9,zz)),'dark')
COLS,ROWS=66,8
def blade():
    G=Group('blade'); h=43.6; zc=UU/2
    cuts=[rr(328,34.8,3,0,zc,6)]
    usb=[(197,31),(210,31)]
    cuts+=[rr(9.6,3.8,1.85,x,z,6) for x,z in usb]+[circ(4.3,181,31,28),rr(7.4,2.4,1.15,-172.5,34.6,5)]
    G.add(plate([rr(482.6,h,1.6,0,zc,4)]+cuts,3,.45,2,'XZ',(0,0,0)),'blade')
    G.add(hexgrille(COLS,ROWS,5.0,2.1,3.6,0,zc,1.0),'blade')
    G.add(box(332,1,38,0,1,(0,9.2,zc)),'diff')
    for x,z in usb: G.add(box(9.4,1,3.6,0,1,(x,4.4,z)),'dark'); G.add(box(6.6,3.4,.8,.15,1,(x,2.9,z)),'steel')
    G.add(lathe([(4.1,1.4),(4.1,.2),(3.7,-.2),(3.1,-.2),(2.9,.25),(0,.35)],40,'Y',(181,.2,31)),'alu')
    G.add(box(7.2,1.2,2.2,.5,2,(-172.5,1.0,34.6)),'led')
    ears(G,h)
    # ejector lever: machined bar on a pivot with an orange touch point
    G.add(plate([rr(56,8.4,2.4,197,12.6,6),rr(18,2.8,1.35,206,12.6,5)],7.2,.8,3,'XZ',(0,-7.6,0)),'alu')
    G.add(plate([rr(11.5,8.8,2.4,173.6,12.6,6)],8.2,1.0,3,'XZ',(0,-8.3,0)),'orange')
    G.add(cyl(2.6,2.2,.4,28,'Y',(219.5,-8.2,12.6)),'steel'); G.add(box(60,1,10.4,.2,1,(197,-.2,12.6)),'graphite')
    # body: folded sheet, lid with pressed ribs, guide rails
    G.add(openfront(box(439,597,40.4,.8,2,(0,302,zc-.4))),'blade')
    G.add(plate([rr(440.4,540,1.2,0,331,3)]+[circ(3.1,sx*210,y,18) for sx in(1,-1) for y in(78,330,584)],1.2,.35,1,'XY',(0,0,zc+20.9)),'blade')
    for x in(-128,0,128): G.add(plate([rr(16,380,8,x,340,10)],1.6,.75,3,'XY',(0,0,zc+21.7)),'blade')
    for sx in(1,-1):
        for y in(78,330,584): G.add(screw(2.7,.9,(sx*210,y,zc+20.3),'Z'),'steel')
        G.add(box(2.6,596,8.6,.5,2,(sx*220.4,303,7.6)),'steel')
        for y in(24,150,276,402,528): G.add(cyl(2.3,1.2,.4,20,'X',(sx*222,y,7.6)),'steel')
        for y in(40,206,372,538): G.add(cyl(1.7,.8,.3,16,'X',(sx*219.8,y,36.5)),'blade')
    return G.build()
PORTX=[82-19*13.6/2+13.6*k for k in range(20)]; PORTZ=[27.5,60.5]
def ports(): return [(PORTX[i%20],PORTZ[1-i//20]) for i in range(40)]
def ledger():
    G=Group('ledger'); h=88.1; zc=UU
    rec=rr(160,68,5,-142,zc,8)
    holes=[rr(11.8,9.2,.9,x,z,3) for x,z in ports()]; ld=[circ(1.15,x,z+8.6,14) for x,z in ports()]
    G.add(plate([rr(482.6,h,1.6,0,zc,4),rec]+holes+ld,3,.45,2,'XZ',(0,0,0)),'blade')
    G.add(box(166,2,74,0,1,(-142,8.4,zc)),'graphite')
    G.add(plate([rr(163,71,6.5,-142,zc,8),rr(160,68,5,-142,zc,8)],6,.0,1,'XZ',(0,2.2,0)),'graphite')
    for x,z in ports():
        G.add(plate([rr(13,10.4,.9,x,z,2),rr(10.6,8.0,.6,x,z,2)],9,.25,1,'XZ',(0,2.4,0)),'port'); G.add(box(12,1,9.6,0,1,(x,11.2,z)),'dark')
        for s in(-1,1): G.add(cyl(1.55,5,.35,14,'Y',(x+s*2.6,8.6,z-.4)),'ceramic')
        G.add(cyl(1.05,1.2,.3,12,'Y',(x,.7,z+8.6)),'led')
    ears(G,h)
    G.add(openfront(box(439,597,84.8,.8,2,(0,302,zc-.4))),'blade')
    G.add(plate([rr(440.4,540,1.2,0,331,3)],1.2,.35,1,'XY',(0,0,zc+43.1)),'blade')
    for sx in(1,-1): G.add(box(2.6,596,8.6,.5,2,(sx*220.4,303,7.6)),'steel')
    for x in(-176,-140,-104): pass
    return G.build()
DC,DR,DP=42,11,9.4                                         # flip-dot matrix: columns, rows, pitch
def clock():
    G=Group('clock'); h=3*UU-.85; zc=3*UU/2
    G.add(plate([rr(482.6,h,1.6,0,zc,4),rr(405,113,4,0,zc,8)],3,.5,3,'XZ',(0,0,0)),'blade')
    G.add(plate([rr(411,119,6,0,zc,8),rr(405.4,113.4,4,0,zc,8)],7,.0,1,'XZ',(0,2.4,0)),'graphite')
    # cell board: every dot sits in its own shallow round seat
    bm=bmesh.new(); n=20
    for r in range(DR):
        for c in range(DC):
            x=(c-(DC-1)/2)*DP; z=zc+(r-(DR-1)/2)*DP; q=DP/2
            sq=[]
            for i in range(n):
                a=2*math.pi*(i+.5)/n; k=1/max(abs(math.cos(a)),abs(math.sin(a))); sq.append((math.cos(a)*q*k,math.sin(a)*q*k))
            O=[bm.verts.new(((x+a)*U,5.6*U,(z+b)*U)) for a,b in sq]; I=[bm.verts.new(((x+math.cos(2*math.pi*(i+.5)/n)*4.45)*U,5.6*U,(z+math.sin(2*math.pi*(i+.5)/n)*4.45)*U)) for i in range(n)]
            J=[bm.verts.new(((x+math.cos(2*math.pi*(i+.5)/n)*4.3)*U,8.6*U,(z+math.sin(2*math.pi*(i+.5)/n)*4.3)*U)) for i in range(n)]
            for i in range(n): k=(i+1)%n; bm.faces.new((O[i],I[i],I[k],O[k])); bm.faces.new((I[i],J[i],J[k],I[k]))
            bm.faces.new(J[::-1])
    bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=2e-5); bm.normal_update()
    if sum(f.normal.y for f in bm.faces)>0: bmesh.ops.reverse_faces(bm,faces=bm.faces)
    G.add(bm,'port'); G.add(box(420,2,122,0,1,(0,10,zc)),'dark'); ears(G,h)
    G.add(box(439,300,128,.8,2,(0,162,zc-.4)),'dark')
    return G.build()
def bedframe():
    G=Group('bedframe'); h=5*UU-.85; zc=5*UU/2
    op=rr(432,190,13,0,zc,14)
    G.add(plate([rr(482.6,h,1.6,0,zc,4),op],3,.6,3,'XZ',(0,0,0)),'blade'); ears(G,h)
    return G.build()
def digit(c,font): 
    G=Group('d'+c); G.add(text3d(c,66,9.5,1.6,font,5,10),'orange'); return G.build()
def slide_mm(n): return SPAN[n]*0.1
def build(bed=True):
    materials(); R={}
    R['shell']=shell(); R['clock']=clock(); R['clock'].location.z=uz(CLOCK_U)*U
    b=blade(); R['blades']={}
    for k,n in enumerate(SERV):
        o=b if k==0 else b.copy()
        if k: bpy.context.scene.collection.objects.link(o)
        o.name='blade_'+n; o.location.z=uz(BLADE_U[n])*U; R['blades'][n]=o
    R['ledger']=ledger(); R['ledger'].location.z=uz(0)*U
    R['bedframe']=bedframe(); R['bedframe'].location.z=uz(BED_U)*U
    f=os.path.join(HERE,'SGX.ttf')
    for c,x in(('4',-166),('0',-112)):
        o=digit(c,f); o.location=(x*U,-2*U,(uz(0)+UU-23.5)*U); R['d'+c]=o
    return R
def slide(R,t=1.0):
    for n,o in R['blades'].items(): o.location.y=-slide_mm(n)*t*U
    R['ledger'].location.y=-slide_mm('ledger-db')*t*U
    for c in'40': R['d'+c].location.y=(-2-slide_mm('ledger-db')*t)*U
